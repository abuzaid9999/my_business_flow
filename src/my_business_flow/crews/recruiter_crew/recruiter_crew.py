from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool, TavilySearchTool

@CrewBase
class RecruiterCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def cv_screener(self) -> Agent:
        return Agent(
            config=self.agents_config["cv_screener"],
            verbose=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
                max_tokens=4000,
                timeout=120,
            ),
            tools=[SerperDevTool(), TavilySearchTool()]
        )

    @agent
    def ranking_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["ranking_analyst"],
            verbose=True,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
                max_tokens=4000,
                timeout=120,
            ),
            tools=[SerperDevTool(), TavilySearchTool()]
        )

    @task
    def screening_task(self) -> Task:
        return Task(
            config=self.tasks_config["screening_task"]
        )

    @task
    def ranking_task(self) -> Task:
        return Task(
            config=self.tasks_config["ranking_task"]
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
