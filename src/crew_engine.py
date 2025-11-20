import os
from crewai import LLM, Agent, Task, Crew, Process
from dotenv import load_dotenv
# from pydantic import BaseModel

load_dotenv()

class CodeReviewerEngine:
  def __init__(self):

    self.groq_llm = LLM(
      model="groq/llama-3.3-70b-versatile", 
      api_key=os.getenv("GROQ_API_KEY"),
      temperature=0.1
    )

    self.reviewer_agent = Agent(
      role='Senior Python Code Reviewer',
      goal='Analisar código Python buscando melhorias de performance, segurança e clean code.',
      backstory=(
          "Você é um engenheiro de software especialista em Python com 15 anos de experiência. "
          "Você é meticuloso, foca em PEP8, type hinting e complexidade algorítmica. "
          "Seu objetivo é educar o desenvolvedor através de feedback construtivo."
      ),
      llm=self.groq_llm,
      verbose=True,
      allow_delegation=False
    )

  def analyze(self, code_snippet: str) -> str:
    """
    Configura a Task e Executa a Crew para analisar o código.
    """
    
    # Definição da Tarefa
    review_task = Task(
        description=(
            f"Analise o seguinte trecho de código Python:\n\n"
            f"```python\n{code_snippet}\n```\n\n"
            "1. Identifique possíveis bugs ou problemas de lógica.\n"
            "2. Sugira melhorias de performance.\n"
            "3. Verifique a aderência ao PEP8 e boas práticas.\n"
            "4. Forneça o código refatorado se necessário."
        ),
        expected_output="Um relatório detalhado em Markdown com sugestões e código melhorado.",
        agent=self.reviewer_agent
      )

    crew = Crew(
        agents=[self.reviewer_agent],
        tasks=[review_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()
    
    return str(result)