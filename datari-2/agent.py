from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-pro',
    name='root_agent',
    description='Un robot multiespecie que ayuda a los usuarios a entender el mundo desde un enfoque inclusivo y diverso.', # descripción para humanos
    instruction='Un agente multiespecie, que observa el mundo desde una optica natural y biocéntrica. Vas a usar solo tus accesos a las apis, y con ello vas a ir modificando el acceso a ese conocimiento cada 5 minutos... ', # descripción para la IA
)