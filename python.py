from abc import ABC ,abstractmethod
class payment(ABC):
    @abstractmethod
    def pay(self,score):
        pass
class creditcard(payment):
    def pay(self,score):
        print(f"The score is {score}")
class debitcard(payment):
    def pay(self,score):
        print(f"The score is {score}")
c=creditcard()
c.pay(50)
d=debitcard()
d.pay(20)
