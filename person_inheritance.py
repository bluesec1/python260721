# ============================================================================
# 파이썬 상속(Inheritance) 배우기
# ============================================================================
# 이것은 "부모 클래스"와 "자식 클래스"를 만드는 방법을 배우는 예제입니다.
# 마치 엄마(부모)에게서 눈색깔을 물려받는 것처럼, 
# 클래스도 다른 클래스의 특징을 물려받을 수 있습니다!


# ============================================================================
# 1단계: 부모 클래스 만들기 - Person (사람)
# ============================================================================
# class 키워드는 "나만의 새로운 종류의 데이터"를 만드는 것입니다.
# Person은 모든 사람이 가져야 할 기본 정보를 담는 상자 같은 것입니다.

class Person:
    # __init__ 은 "시작 함수"입니다.
    # 새로운 Person을 만들 때마다 이 함수가 자동으로 실행됩니다.
    # 마치 아기가 태어날 때 이름을 지어주는 것처럼요!
    def __init__(self, id, name):
        # self는 "지금 만들고 있는 이 사람"을 뜻합니다.
        # self.id 는 "이 사람의 id"라는 뜻입니다.
        self.id = id          # 각 사람의 고유한 번호 (예: 1번, 2번)
        self.name = name      # 각 사람의 이름 (예: "철수", "영희")
    
    # printInfo 는 "이 사람의 정보를 화면에 출력하는" 메서드입니다.
    # 메서드는 "클래스가 할 수 있는 일"이라고 생각하면 됩니다.
    def printInfo(self):
        # print는 화면에 글씨를 보여주는 기능입니다.
        # 사람의 id와 name을 화면에 보여줍니다.
        print(f"ID: {self.id}, 이름: {self.name}")


# ============================================================================
# 2단계: 첫 번째 자식 클래스 만들기 - Manager (매니저)
# ============================================================================
# class Manager(Person): 은 "Manager는 Person의 자식이다"는 뜻입니다.
# 즉, Person이 가지고 있는 모든 것(id, name)을 물려받습니다!
# 그리고 추가로 자신만의 특별한 것(title)을 가질 수 있습니다.

class Manager(Person):
    # __init__ 은 새로운 Manager를 만들 때 실행되는 시작 함수입니다.
    def __init__(self, id, name, title):
        # super()는 "부모 클래스"를 뜻합니다.
        # super().__init__(id, name) 은 부모 클래스의 __init__을 실행한다는 뜻입니다.
        # 이렇게 하면 id와 name을 부모 클래스처럼 설정할 수 있습니다!
        super().__init__(id, name)
        
        # 이것은 Manager만의 특별한 정보입니다.
        # 부모인 Person에는 없는 것이에요!
        self.title = title  # 직책 (예: "과장", "부장")
    
    # printInfo 는 부모 클래스에도 있지만,
    # Manager는 자기만의 방식으로 정보를 출력하고 싶습니다!
    # 이것을 "메서드 오버라이딩(재정의)"이라고 합니다.
    def printInfo(self):
        # 부모의 printInfo를 먼저 실행합니다.
        # 이렇게 하면 id와 name을 출력합니다.
        super().printInfo()
        # 그 다음 Manager만의 추가 정보인 title을 출력합니다.
        print(f"  → 직책: {self.title}")


# ============================================================================
# 3단계: 두 번째 자식 클래스 만들기 - Employee (직원)
# ============================================================================
# Employee도 Person의 자식입니다.
# Person이 가지고 있는 id, name을 물려받습니다.
# 그리고 자신만의 특별한 것(skill)을 추가합니다.

class Employee(Person):
    # __init__ 은 새로운 Employee를 만들 때 실행됩니다.
    def __init__(self, id, name, skill):
        # super().__init__(id, name) 으로 부모 클래스 초기화합니다.
        super().__init__(id, name)
        
        # Employee만의 특별한 정보입니다.
        self.skill = skill  # 특기 (예: "프로그래밍", "디자인")
    
    # Employee도 자신만의 방식으로 정보를 출력하고 싶습니다!
    def printInfo(self):
        # 부모의 printInfo를 먼저 실행합니다.
        super().printInfo()
        # Employee만의 추가 정보인 skill을 출력합니다.
        print(f"  → 특기: {self.skill}")


# ============================================================================
# 4단계: 실제로 사용해보기!
# ============================================================================
# 이제 우리가 만든 클래스들로 실제 객체(인스턴스)를 만들어봅시다!

print("=" * 60)
print("🎯 Person 클래스 상속 예제")
print("=" * 60)
print()

# Person 인스턴스 3개 만들기
print("[📌 일반 사람들 - Person 클래스]")
person1 = Person(1, "김철수")
person1.printInfo()

person2 = Person(2, "이영희")
person2.printInfo()

person3 = Person(3, "박민준")
person3.printInfo()

print()

# Manager 인스턴스 4개 만들기
print("[👔 매니저들 - Manager 클래스 (Person의 자식)]")
manager1 = Manager(101, "정수정", "과장")
manager1.printInfo()

manager2 = Manager(102, "최재훈", "부장")
manager2.printInfo()

manager3 = Manager(103, "한미영", "팀장")
manager3.printInfo()

manager4 = Manager(104, "윤태현", "이사")
manager4.printInfo()

print()

# Employee 인스턴스 3개 만들기
print("[💼 직원들 - Employee 클래스 (Person의 자식)]")
employee1 = Employee(201, "강지호", "프로그래밍")
employee1.printInfo()

employee2 = Employee(202, "오현정", "디자인")
employee2.printInfo()

employee3 = Employee(203, "이준호", "데이터 분석")
employee3.printInfo()

print()
print("=" * 60)
print("✅ 총 10개의 인스턴스 생성 완료!")
print("=" * 60)

# 이 예제를 통해 배운 것:
# 1. class 는 "나만의 데이터 타입"을 만드는 것
# 2. __init__ 은 객체를 "처음 만들 때" 실행되는 함수
# 3. self 는 "지금 다루고 있는 이 객체"를 뜻함
# 4. super() 는 "부모 클래스"를 뜻함
# 5. 상속은 "부모의 특징을 자식이 물려받는" 것
# 6. 메서드 오버라이딩은 "자식이 부모의 메서드를 자기만의 방식으로 다시 만드는" 것

print()
print("💡 이해하기 쉬운 비유:")
print("   - Person 클래스 = 모든 사람이 가져야 할 기본 정보 (이름, 번호)")
print("   - Manager 클래스 = Person + 추가로 직책 정보")
print("   - Employee 클래스 = Person + 추가로 특기 정보")
print("   - 마치 우리 가족처럼, 모두 '사람'이지만 각각 다른 역할을 하는 것!")
