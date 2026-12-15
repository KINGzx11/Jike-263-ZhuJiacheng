# ============================================================
# 第 3 周：面向对象（OOP）小练手
# ============================================================

class BankAccount:
    def __init__(self,name,money=0):
        self.name = name
        self.__money = money
    def show(self):
        print(f"{self.name} has {self.__money}")
    def despoit(self,amount):
        if amount<=0:
            print("存款必须大于 0")
        else:
            self.__money=self.__money+amount
    def withdraw(self,amount):
        if self.__money<amount:
            print("滚蛋穷鬼")
        else:
            self.__money = self.__money - amount
a = BankAccount("傻逼",11000)


        
# ====== 第 1 题：类、属性、访问限制 ======
# 任务：定义一个银行账户类 BankAccount
# 1. 类属性：bank_name = "Python银行"
# 2. __init__(self, owner, balance=0)：
#    - 公开实例属性：owner（户主名）
#    - 私有实例属性：__balance（余额，默认 0）
# 3. 方法 deposit(self, amount)：存钱，只有 amount > 0 才加到余额，否则打印 "存款金额必须大于0"
# 4. 方法 withdraw(self, amount)：取钱，
#    - 若 amount <= 0，打印 "取款金额必须大于0"
#    - 若 amount > 余额，打印 "余额不足"
#    - 否则扣减余额
# 5. 方法 get_balance(self)：返回当前余额
#
# 测试代码（写完类后取消下面注释运行）：
# acc = BankAccount("张三", 100)
# acc.deposit(50)
# acc.withdraw(200)
# acc.withdraw(80)
# print(BankAccount.bank_name, acc.owner, acc.get_balance())
# 预期输出：
# 余额不足
# Python银行 张三 70


class Employee:
    def __init__(self,name,sa = 0):
        self.name = name
        self.sa = sa
    def fuck(self):

        print(f"{self.name} has {self.sa}")
    def eat(self):
        print(f"{self.name} is eatting")

b = Employee("zhangsan",4444)
b.fuck()

class Waibao(Employee):
    def __init__(self,name,sa,ex=1):
        super().__init__(name,sa)
        self.ex  = ex
    def fuck(self):
        print(f"{self.name} has {self.sa*self.ex}")
c=Employee("废物外包",100)
d = Waibao("有钱外包",100,3)
c.fuck()
d.fuck()

# ====== 第 2 题：继承、super() 与多态 ======
# 任务：
# 1. 定义父类 Employee：
#    - __init__(self, name, base_salary)：保存姓名和底薪
#    - 方法 calc_salary(self)：直接返回 base_salary
# 2. 定义子类 FullTimeEmployee(Employee)：
#    - __init__(self, name, base_salary, bonus)：用 super().__init__(...) 初始化 name 和 base_salary，再保存 bonus
#    - 重写 calc_salary(self)：返回 底薪 + bonus
# 3. 定义子类 PartTimeEmployee(Employee)：
#    - __init__(self, name, hours, hourly_rate)：用 super().__init__(name, 0) 初始化，再保存 hours 和 hourly_rate
#    - 重写 calc_salary(self)：返回 hours * hourly_rate
# 4. 写一个普通函数 show_salaries(staff_list)：
#    遍历列表中的每个员工对象，统一调用它们的 calc_salary() 并打印 "<姓名>: <实发工资>元"
#
# 测试代码（写完后取消下面注释运行）：
# staff = [
#     FullTimeEmployee("Alice", 8000, 2000),
#     PartTimeEmployee("Bob", 40, 100),
# ]
# show_salaries(staff)
# 预期输出：
# Alice: 10000元
# Bob: 4000元


# ====== 第 3 题（选做，衔接第 4 周模型思维）：简单模型基类 ======
# 任务：
# 1. 定义父类 BaseModel：
#    - 类属性 count = 0（每创建一个模型实例就自动 +1）
#    - 方法 forward(self, x)：直接写 pass 或 raise NotImplementedError("子类必须实现 forward")
# 2. 定义子类 LinearModel(BaseModel)：
#    - __init__(self, w, b)：先调用 super().__init__()（让计数+1），再保存 w 和 b
#    - 重写 forward(self, x)：返回 w * x + b
#
# 测试代码（写完后取消注释运行）：
# m1 = LinearModel(2, 1)
# m2 = LinearModel(3, -1)
# print("输出:", m1.forward(5), m2.forward(5))
# print("已创建模型数:", BaseModel.count)
# 预期输出：
# 输出: 11 14
# 已创建模型数: 2
#kkk