from abc import ABC, abstractmethod


class DigitalSchool(ABC):
    def __init__(self, name, city, country, courses):
        self.__name = name
        self.__city = city
        self.__country = country
        self.__courses = courses

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def city(self):
        return self.__city

    @city.setter
    def city(self, value):
        self.__city = value

    @property
    def country(self):
        return self.__country

    @country.setter
    def country(self, value):
        self.__country = value

    @property
    def courses(self):
        return self.__courses

    @courses.setter
    def courses(self, value):
        self.__courses = value

    def show_school_info(self):
        return {
            "ime": self.__name,
            "grad": self.__city,
            "država": self.__country,
            "kursevi": self.__courses,
        }

    @abstractmethod
    def organize_hackathon(self):
        pass


class DS_Sarajevo(DigitalSchool):
    def __init__(self, name, city, country, courses, student_number):
        super().__init__(name, city, country, courses)
        self.__student_number = student_number

    @property
    def student_number(self):
        return self.__student_number

    @student_number.setter
    def student_number(self, value):
        self.__student_number = value

    def SCF(self):
        print(
            f"Spring Code Fest u DS Sarajevo okuplja studente i njihove mentore "
            f"na kreativnom takmičenju u razvoju softverskih rješenja."
        )

    def organize_hackathon(self):
        return (
            f"DS Sarajevo organizuje hackathon za {self.__student_number} studenata: "
            "formiraju se timovi, određuju se mentori i zadaci, a pobjednički projekti "
            "se prezentuju i ocjenjuju."
        )


if __name__ == "__main__":
    school = DS_Sarajevo(
        name="Digital School Sarajevo",
        city="Sarajevo",
        country="Bosna i Hercegovina",
        courses=["Python", "PhpMySQL"],
        student_number=120,
    )

    print(school.show_school_info())
    school.SCF()
    print(school.organize_hackathon())