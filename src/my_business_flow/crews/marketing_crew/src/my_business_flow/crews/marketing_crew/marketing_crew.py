from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class MarketingCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def content_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config["content_strategist"],
            verbose=True,
            llm=LLM(
                model="gemini/gemini-1.5-flash",
                temperature=0.7,
                max_tokens=4000,
                timeout=120,
            )
        )

    @agent
    def social_media_manager(self) -> Agent:
        return Agent(
            config=self.agents_config["social_media_manager"],
            verbose=True,
            llm=LLM(
                model="gemini/gemini-1.5-flash",
                temperature=0.7,
                max_tokens=4000,
                timeout=120,
            )
        )

    @task
    def strategy_task(self) -> Task:
        return Task(config=self.tasks_config["strategy_task"])

    @task
    def social_media_task(self) -> Task:
        return Task(config=self.tasks_config["social_media_task"])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
