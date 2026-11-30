from abc import ABC, abstractmethod

class Student:
    def __init__(self, name, skills, interests):
        self.__name, self.__skills, self.__interests = name, skills.copy(),
        interests.copy()
    
    def name(self):
        return self.__name
    @property
    def skills(self):
        return self.__skills.copy()
    @property
    def interests(self):
        return self.__interests.copy()

class Career(ABC):
    def __init__(self, name, targets, skill_weights, interest_weights, roadmap):
        self.name, self.targets = name, targets
        self.skill_weights, self.interest_weights, self.roadmap = skill_weights,
        interest_weights, roadmap
    def average(self, ratings, weights):
        total = sum(weights.values())
        if total == 0: return 0
        return sum(ratings.get(k, 0) * w for k, w in weights.items()) / total
    def score(self, student, interest_ratio):
        interest = self.average(student.interests, self.interest_weights)
        skill = self.average(student.skills, self.skill_weights)
        return round((interest * interest_ratio + skill * (1 - interest_ratio)) * 20, 2)
    @abstractmethod
    def calculate_match(self, student):
        pass
    def skill_gaps(self, student):
        return {k: (student.skills.get(k, 0), v) for k, v in self.targets.items()
                if student.skills.get(k, 0) < v}

class SoftwareDeveloper(Career):
    def __init__(self):
        super().__init__("Software Developer", {"python": 4, "problem_solving": 4},
                         {"python": .6, "problem_solving": .4},
                         {"coding": 1}, ["Python", "OOP", "DSA", "SQL", "Projects"])
    def calculate_match(self, student):
        return self.score(student, .4)

class AIMLEngineer(Career):
    def __init__(self):
        super().__init__("AI/ML Engineer", {"python": 4, "mathematics": 4},
                         {"python": .4, "mathematics": .3, "data_analysis": .3},
                         {"ai": .7, "data": .3},
                         ["Python", "Mathematics", "NumPy", "Pandas", "Machine Learning"])
    def calculate_match(self, student):
        return self.score(student, .6)

class DataAnalyst(Career):
    def __init__(self):
        super().__init__("Data Analyst", {"data_analysis": 4, "mathematics": 3},
                         {"data_analysis": .5, "mathematics": .3, "python": .2},
                         {"data": .8, "business": .2},
                         ["Excel", "SQL", "Statistics", "Python", "Power BI"])
    def calculate_match(self, student):
        return self.score(student, .5)

class CareerFinder:
    def __init__(self):
        self.careers = [SoftwareDeveloper(), AIMLEngineer(), DataAnalyst()]
    def recommend(self, student):
        results = [(c, c.calculate_match(student)) for c in self.careers]
        return sorted(results, key=lambda item: item[1], reverse=True)
    def display(self, student):
        results = self.recommend(student)
        print("\nCAREER MATCHES")
        for career, score in results: print(f"{career.name}: {score}%")
        best = results[0][0]
        print(f"\nBest career for {student.name}: {best.name}")
        gaps = best.skill_gaps(student)
        print("\nSKILL GAPS (current -> target)")
        if gaps:
            for skill, (current, target) in gaps.items():
                print(f"{skill}: {current} -> {target}")
        else: print("No skill gaps in the assessed areas.")
        print("\nLEARNING ROADMAP")
        for number, topic in enumerate(best.roadmap, 1): print(f"{number}. {topic}")

def get_rating(label):
    while True:
        try:
            value = int(input(f"Rate your {label} (1-5): "))
            if 1 <= value <= 5: return value
            print("Enter a number from 1 to 5.")
        except ValueError: print("Please enter a whole number.")

def main():
    name = input("Enter your name: ").strip()
    while not name:
        print("Name cannot be empty.")
        name = input("Enter your name: ").strip()
    skill_names = ["python", "problem_solving", "mathematics", "data_analysis"]
    interest_names = ["coding", "ai", "data", "business"]
    skills = {item: get_rating(item.replace("_", " ")) for item in skill_names}
    interests = {item: get_rating(item) for item in interest_names}
    CareerFinder().display(Student(name, skills, interests))

if __name__ == "__main__":
    main()
