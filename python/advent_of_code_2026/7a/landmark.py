from typing import TYPE_CHECKING

from .point import Point

if TYPE_CHECKING:
    from definition import Definition

class CircularReferenceError(RuntimeError):
    def __init__(self, name) -> None:
        super().__init__(f'Circular reference at {name}')

class IncalculableLandmarkError(RuntimeError):
    def __init__(self, name) -> None:
        super().__init__(f'Location of {name} is incalculable.')

class Landmark:
    def __init__(self, name: str) -> None:
        self.name = name
        self._definitions: list[Definition] = []
        self.is_calculating = False
        self._location: Point | None = None

    def __repr__(self) -> str:
        return f'{self.name} ' + \
            '; '.join(definition.__repr__() for definition in self._definitions)

    def define(self, definition: 'Definition') -> None:
        self._definitions.append(definition)
        self._definitions.sort(key=lambda d: d.priority)

    @property
    def is_calculated(self) -> bool:
        return self._location is not None

    @property
    def location(self) -> Point:
        if self.is_calculating:
            raise CircularReferenceError(self.name)
        if self._location is None:
            try:
                self.is_calculating = True
                self._location = self._calculate_location()
            finally:
                self.is_calculating = False
        return self._location

    @property
    def references(self) -> set['Landmark']:
        return {
            reference
            for definition in self._definitions
            for reference in definition.references
        }

    def _calculate_location(self) -> Point:
        definitions = sorted(
            self._definitions,
            key=lambda d: all(r.is_calculated for r in d.references),
            reverse=True,
        )
        for definition in definitions:
            try:
                return definition.calculate()
            except CircularReferenceError, IncalculableLandmarkError:
                pass
        raise IncalculableLandmarkError(self.name)
