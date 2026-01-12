from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

class AIAnalyzer:
    def __init__(self):
        # Assumes Ollama is running locally with llama3
        try:
            self.llm = Ollama(model="llama3")
        except Exception:
            self.llm = None
            print("Aviso: Ollama não detectado. IA em modo offline.")

    def analyze_and_suggest(self, error_type, description):
        if not self.llm:
            return "Sugestão padrão: Verifique a conexão com o banco de dados e reinicie o Access."

        template = """
        Você é um especialista em suporte técnico para ERPs legados em Microsoft Access.
        O sistema detectou o seguinte erro:
        Tipo: {error_type}
        Descrição: {description}

        Com base nisso, forneça uma solução técnica curta e precisa para o cliente em Português Brasileiro.
        """
        prompt = PromptTemplate.from_template(template)
        chain = prompt | self.llm
        
        try:
            return chain.invoke({"error_type": error_type, "description": description})
        except Exception as e:
            return f"Erro na análise de IA: {e}"
