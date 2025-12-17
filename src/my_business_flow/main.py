#!/usr/bin/env python
from crewai.flow.flow import Flow, listen, start
from my_business_flow.crews.recruiter_crew.recruiter_crew import RecruiterCrew
from my_business_flow.crews.marketing_crew.marketing_crew import MarketingCrew

class MyBusinessFlow(Flow):

    @start()
    def run_recruiter(self):
        positions = [
            {"position": "Data Analyst", "requirements": "Python, SQL, Power BI, 3+ years experience"},
            {"position": "Software Engineer", "requirements": "Python, Django, AWS"},
            {"position": "Product Manager", "requirements": "Agile, roadmapping, 3+ years"}
        ]
        
        results = RecruiterCrew().crew().kickoff_for_each(inputs=positions)
        return results

    @listen(run_recruiter)
    def run_marketing(self, recruiter_results):
        result = MarketingCrew().crew().kickoff(inputs={
            "product": "AI Recruitment Platform",
            "target_audience": "HR departments and hiring managers"
        })
        return result

def kickoff():
    flow = MyBusinessFlow()
    result = flow.kickoff()
    return result

if __name__ == "__main__":
    kickoff()
