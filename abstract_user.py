from abc import ABC, abstractmethod

class AbstractUser(ABC):

    @abstractmethod
    def menu(self):
        """
        Setiap role wajib memiliki menu masing-masing
        """
        pass

    @abstractmethod
    def get_role(self):
        """
        Setiap role wajib mengembalikan nama role
        """
        pass