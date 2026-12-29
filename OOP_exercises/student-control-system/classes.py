class Student():
    def __init__(self,name,section,spanish,english,social_sciences,science):
        self.name=name
        self.section=section
        self.spanish=float(spanish)
        self.english=float(english)
        self.social_sciences=float(social_sciences)
        self.science=float(science)

    def calculate_gpa(self):
        gpa=(self.spanish+self.english+self.social_sciences+self.science)/4
        return gpa

    def failed_subjects(self):

        failed_subjects={}
        
        if self.spanish<60:
            failed_subjects['Spanish']=self.spanish
        
        if self.english<60:
            failed_subjects['English']=self.english
        
        if self.social_sciences<60:
            failed_subjects['Social Sciences']=self.social_sciences
        
        if self.science<60:
            failed_subjects['Science']=self.science

        return failed_subjects

    def student_to_dict(self):
        student_dict={
                        'full_name': self.name,
                        'section': self.section,
                        'spanish': self.spanish,
                        'english': self.english,
                        'social_sciences':self.social_sciences,
                        'science': self.science
                    }

        return student_dict