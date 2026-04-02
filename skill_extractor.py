
def load_skills():

    with open("resume_ai_project/data/skills.txt","r") as f:
        skills = f.read().splitlines()

    return skills


def extract_skills(resume):

    skills = load_skills()

    found=[]

    resume=resume.lower()

    for skill in skills:

        if skill in resume:
            found.append(skill)

    return found
