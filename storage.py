from abc import ABC, abstractmethod


class Storage(ABC):
    @abstractmethod
    def get_order(self, user_id: int) -> dict:
        pass

    @abstractmethod
    def update_order(self, user_id: int, **kwargs) -> None:
        pass

    @abstractmethod
    def clear_order(self, user_id: int) -> None:
        pass