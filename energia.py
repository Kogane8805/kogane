import discord
from discord.ext import commands
import random

# ======================
# CONTROLE DE USOS
# ======================
energia_usos = {}
LIMITE_USOS = 5

# ======================
# ESCALAS DE ENERGIA
# ======================
ENERGIAS = [
    {
        "nome": "Ⅰ — Eco Residual",
        "chance": 30,
        "cor": discord.Color.dark_grey(),
        "texto": (
            "A energia amaldiçoada manifesta-se de forma mínima e fragmentada.\n"
            "O fluxo é fraco, irregular e se dispersa rapidamente, tornando difícil\n"
            "qualquer forma de sustentação prolongada.\n\n"
            "A resposta à intenção é limitada, exigindo esforço elevado para resultados\n"
            "modestos. Técnicas perdem eficiência e alcance neste estágio.\n\n"
            "Esse nível impõe restrições claras e força o uso de estratégia, preparo\n"
            "e condições externas para compensar a baixa intensidade energética.\n\n"
            "Você inicia com a quantidade de **500** de Energia Amaldiçoada"
        ),
        "imagem": "https://i.ibb.co/dJ6bz2Tg/Eco-Residual.gif"
    },
    {
        "nome": "Ⅱ — Fluxo Estável",
        "chance": 30,
        "cor": discord.Color.blue(),
        "texto": (
            "A energia amaldiçoada mantém um fluxo coeso, previsível e funcional.\n"
            "A densidade permanece dentro dos padrões conhecidos, sem oscilações\n"
            "significativas ou sinais de sobrecarga.\n\n"
            "Esse estágio permite uso consistente de técnicas básicas e intermediárias,\n"
            "oferecendo controle confiável e desgaste controlado.\n\n"
            "Representa equilíbrio e estabilidade, servindo como base sólida para\n"
            "desenvolvimento gradual e aprimoramento técnico.\n\n"
            "Você inicia com a quantidade de **650** de Energia Amaldiçoada"
        ),
        "imagem": "https://i.ibb.co/4nV3Vj6c/Fluxo-Est-vel.gif"
    },
    {
        "nome": "Ⅲ — Convergência Ativa",
        "chance": 20,
        "cor": discord.Color.green(),
        "texto": (
            "A concentração de energia amaldiçoada é superior à média e apresenta\n"
            "estrutura bem definida. O fluxo responde de forma clara e eficiente\n"
            "à intenção.\n\n"
            "A presença energética torna-se perceptível, mesmo sem liberação total,\n"
            "permitindo aplicações prolongadas e maior impacto com custo reduzido.\n\n"
            "Esse nível indica afinidade natural e costuma estar associado a evolução\n"
            "acelerada quando devidamente controlado.\n\n"
            "Você inicia com a quantidade de **700** de Energia Amaldiçoada"
        ),
        "imagem": "https://i.ibb.co/6JB39CTF/Converg-ncia-Ativa.gif"
    },
    {
        "nome": "Ⅳ — Núcleo Dominante",
        "chance": 15,
        "cor": discord.Color.orange(),
        "texto": (
            "A energia amaldiçoada atinge alta densidade e permanece ativa mesmo em\n"
            "estado passivo. O fluxo é intenso e exerce pressão direta sobre o ambiente.\n\n"
            "A energia tende a amplificar efeitos e alcance das técnicas, tornando\n"
            "confrontos diretos significativamente mais perigosos.\n\n"
            "Esse nível é raro e exige controle rigoroso. Uso inadequado pode causar\n"
            "desgaste severo, instabilidade ou perda de eficiência a longo prazo.\n\n"
            "Você inicia com a quantidade de **800** de Energia Amaldiçoada"
        ),
        "imagem": "https://i.ibb.co/h1ftgGTX/N-cleo-Dominante.gif"
    },
    {
        "nome": "Ⅴ — Aberração da Natureza",
        "chance": 5,
        "cor": discord.Color.dark_red(),
        "texto": (
            "A energia amaldiçoada não segue qualquer padrão reconhecido.\n"
            "Sua densidade, comportamento e resposta variam de forma imprevisível,\n"
            "tornando medições confiáveis praticamente impossíveis.\n\n"
            "O fluxo pode alternar entre supressão total e liberação extrema sem aviso,\n"
            "ignorando limitações convencionais e modelos de controle.\n\n"
            "Essa classificação não representa um nível superior comum, mas uma\n"
            "exceção absoluta. O potencial não pode ser estimado, comparado ou contido.\n\n"
            "Você inicia com a quantidade de **1000** de Energia Amaldiçoada"
        ),
        "imagem": "https://i.ibb.co/qMtGPNgy/Aberra-o-da-Natureza.gif"
    }
]

# ======================
# FUNÇÃO DE SORTEIO
# ======================
def sortear_energia():
    return random.choices(
        ENERGIAS,
        weights=[energia["chance"] for energia in ENERGIAS],
        k=1
    )[0]

# ======================
# REGISTRO DO COMANDO
# ======================
def registrar_comandos(bot: commands.Bot, CANAIS_ENERGIA):

    @bot.command(name="energia")
    async def energia(ctx):

        # ❌ fora dos canais de energia → bot ignora
        if ctx.channel.id not in CANAIS_ENERGIA:
            return

        user_id = ctx.author.id
        energia_usos.setdefault(user_id, 0)

        if energia_usos[user_id] >= LIMITE_USOS:
            return

        energia_usos[user_id] += 1
        resultado = sortear_energia()

        embed = discord.Embed(
            title=f"Escala Energética — {resultado['nome']}",
            description=resultado["texto"],
            color=resultado["cor"]
        )

        embed.set_image(url=resultado["imagem"])
        embed.set_footer(
            text=f"Leituras restantes: {LIMITE_USOS - energia_usos[user_id]}"
        )

        await ctx.send(embed=embed)
