from abc import ABC, abstractmethod
from typing import List, Dict

class BaseLLMProvider(ABC):
    """
    الواجهة المجردة (Interface) لجميع مزودي النماذج اللغوية.
    تضمن توحيد طريقة الاتصال بغض النظر عن نوع الخادم (محلي/سحابي).
    """
    @abstractmethod
    def generate_response(self, messages: List[Dict[str, str]], temperature: float = 0.0) -> str:
        pass

    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass