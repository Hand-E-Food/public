#!/usr/bin/env python3

import importlib.util
import sys
from collections.abc import Callable
from pathlib import Path
import time
from types import ModuleType
from typing import Literal

from colorama import Fore

type Expectation = str | None

LETTERS = 'abcdefghijklmnopqrstuvwxyz'

class Orchestrator:
    def __init__(self, day) -> None:
        self.folder = Path(__name__).parent / day
        self.solver = self._import_solver()

    def _import_solver(self) -> ModuleType:
        name = 'solver'
        path = self.folder / '__init__.py'
        spec = importlib.util.spec_from_file_location(name, path)
        if spec is None or spec.loader is None:
            raise ImportError(f"Could not load module from {path}")
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        return module

    def execute(self) -> None:
        if not (self.folder / '1.txt').exists():
            return
        expectations = self._read_expectations()
        index = self._execute_part(1, self.solver.solve_part_1, expectations)
        self._execute_part(2, self.solver.solve_part_2, expectations[index:])

    def _execute_part(self,
        part: Literal[1, 2],
        solve: Callable[[str], int | str],
        expectations: list[Expectation],
    ) -> int:
        index = 0
        all_passed = True
        while True:
            if index >= len(expectations):
                break
            expectation = expectations[index]
            if expectation is None:
                break
            if expectation != 'skip':
                letter = LETTERS[index]
                output, ms = self._solve(solve, self._read_input(part, letter))
                if output == expectation:
                    print(f'{part}{letter} {Fore.GREEN}PASS{Fore.RESET} {ms:.3f}ms: {output}')
                else:
                    print(f'{part}{letter} {Fore.RED}FAIL{Fore.RESET} {ms:.3f}ms: {output} != {expectation}')
                    all_passed = False
            index += 1
        if index != 0:
            output, ms = self._solve(solve, self._read_input(part))
            print(f'{part} {Fore.GREEN if all_passed else Fore.RED}FINAL{Fore.RESET} {ms:.3f}ms: {output}')
        return index + 1

    def _read_expectations(self) -> list[Expectation]:
        with open(self.folder / 'expect.txt', 'r', encoding='utf8') as file:
            return [self._read_expectation(line) for line in file]

    def _read_expectation(self, line) -> Expectation:
        line = line.strip()
        return None if line == '' else line

    def _read_input(self, part: int, letter: str = '') -> str:
        path = self.folder / f'{part}{letter}.txt'
        if not path.exists():
            path = self.folder / f'1{letter}.txt'
        with open(path, 'r', encoding='utf8') as file:
            return file.read()

    def _solve(self, solve: Callable[[str], int | str], input_text: str) -> tuple[str, float]:
        start_time = time.perf_counter()
        output = solve(input_text)
        end_time = time.perf_counter()
        return str(output), (end_time - start_time) * 1000

def main(*days: str) -> None:
    if len(days) == 0:
        days = tuple(map(str, range(1, 13)))
    for d in days:
        print(f'{Fore.YELLOW}Day {d}{Fore.RESET}')
        Orchestrator(d).execute()

if __name__ == '__main__':
    main(*sys.argv[1:])
