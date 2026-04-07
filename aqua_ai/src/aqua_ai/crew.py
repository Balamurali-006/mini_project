"""
AQUA-AI Crew - Main orchestrator for water quality assessment agents
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

@CrewBase
class AquaAiCrew():
    """AQUA-AI Crew for Water Filter Quality Intelligence System"""

    agents: list[BaseAgent]
    tasks: list[Task]

    # Load agent and task configurations from YAML files
    # https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    
    @agent
    def document_agent(self) -> Agent:
        """Parses water test reports and extracts structured data"""
        return Agent(
            config=self.agents_config['document_agent'],
            verbose=True
        )

    @agent
    def compliance_agent(self) -> Agent:
        """Evaluates compliance against NSF 42 and NSF 53 standards"""
        return Agent(
            config=self.agents_config['compliance_agent'],
            verbose=True
        )

    @agent
    def fraud_agent(self) -> Agent:
        """Detects anomalies and potential fraud in test results"""
        return Agent(
            config=self.agents_config['fraud_agent'],
            verbose=True
        )

    @agent
    def prediction_agent(self) -> Agent:
        """Predicts filter failure risk and longevity"""
        return Agent(
            config=self.agents_config['prediction_agent'],
            verbose=True
        )

    @agent
    def trust_agent(self) -> Agent:
        """Generates trust score from multiple signals"""
        return Agent(
            config=self.agents_config['trust_agent'],
            verbose=True
        )

    @agent
    def explanation_agent(self) -> Agent:
        """Creates human-readable explanations of findings"""
        return Agent(
            config=self.agents_config['explanation_agent'],
            verbose=True
        )

    @agent
    def memory_agent(self) -> Agent:
        """Manages persistent storage of analysis results"""
        return Agent(
            config=self.agents_config['memory_agent'],
            verbose=True
        )

    # Task definitions
    @task
    def document_extraction_task(self) -> Task:
        return Task(
            config=self.tasks_config['document_extraction_task'],
            agent=self.document_agent()
        )

    @task
    def compliance_evaluation_task(self) -> Task:
        return Task(
            config=self.tasks_config['compliance_evaluation_task'],
            agent=self.compliance_agent()
        )

    @task
    def fraud_detection_task(self) -> Task:
        return Task(
            config=self.tasks_config['fraud_detection_task'],
            agent=self.fraud_agent()
        )

    @task
    def risk_prediction_task(self) -> Task:
        return Task(
            config=self.tasks_config['risk_prediction_task'],
            agent=self.prediction_agent()
        )

    @task
    def trust_score_task(self) -> Task:
        return Task(
            config=self.tasks_config['trust_score_task'],
            agent=self.trust_agent()
        )

    @task
    def explanation_task(self) -> Task:
        return Task(
            config=self.tasks_config['explanation_task'],
            agent=self.explanation_agent()
        )

    @task
    def memory_storage_task(self) -> Task:
        return Task(
            config=self.tasks_config['memory_storage_task'],
            agent=self.memory_agent(),
            output_file='analysis_result.md'
        )

    @crew
    def crew(self) -> Crew:
        """
        Create the AQUA-AI Crew with sequential task execution
        Tasks execute in order with output from each task passed to the next
        """
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
