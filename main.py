import discord
from discord.ext import commands
from key import TOKEN
import energia
import help
from keep_alive import keep_alive

# ======================
# INTENTS
# ======================
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

# ======================
# IDS DOS CANAIS
# ======================
CANAL_REGISTRO_ID = 1462665774161203260

CANAIS_ENERGIA = {
    1459163492992028744,
    1459163530128527521
}

CANAL_COMANDOS_ID = 1463020237380386950

# ======================
# CHECK GLOBAL (SILENCIOSO)
# ======================
@bot.check
async def checar_canais(ctx):
    if ctx.guild is None:
        return True  # permite DM, se houver

    return ctx.channel.id in (
        CANAIS_ENERGIA
        | {CANAL_COMANDOS_ID}
        | {CANAL_REGISTRO_ID}
    )

# ======================
# REGISTRO DE MÓDULOS
# ======================
help.registrar_help(bot)
energia.registrar_comandos(bot, CANAIS_ENERGIA)

# ======================
# CONFIGURAÇÃO DOS LADOS
# ======================
SIDES = {
    "side_1": {
        "label": "Feiticeiros",
        "style": discord.ButtonStyle.primary,
        "role_id": 1462860248732795223,
        "title": "🧙‍♂️ Caminho dos Feiticeiros",
        "description": """Feiticeiros Jujutsu são indivíduos formalmente treinados na manipulação e controle da energia amaldiçoada.
Atuam na contenção, exorcismo e erradicação de espíritos amaldiçoados, seguindo protocolos, hierarquias e métodos desenvolvidos ao longo de gerações.

Sua função principal é manter o equilíbrio entre o mundo humano e as manifestações amaldiçoadas.
Disciplina, controle emocional e domínio técnico são essenciais para sua atuação.

Embora operem dentro de estruturas rígidas, feiticeiros jujutsu representam a principal linha de defesa contra a proliferação descontrolada das maldições.""",
        "image": "https://i.ibb.co/GqVdTvF/Feiticeiros.gif"
    },

    "side_2": {
        "label": "Mestre de Maldições",
        "style": discord.ButtonStyle.success,
        "role_id": 1462860248732795223,
        "title": "📿 Caminho Proibido",
        "description": """Mestres das Maldições são usuários que abandonaram deliberadamente os limites impostos pelas práticas convencionais.
Manipulam maldições de forma consciente e estratégica, distorcendo técnicas, estruturas e princípios fundamentais do jujutsu.

Não buscam equilíbrio, contenção ou coexistência.
Seu objetivo é domínio, expansão e controle absoluto sobre a energia amaldiçoada.

Indivíduos classificados dessa forma são extremamente raros e considerados ameaças de alto nível.
Sua atuação está frequentemente associada a eventos anômalos, falhas de contenção e colapsos de sistemas inteiros.""",
        "image": "https://i.ibb.co/BHdRC6Zv/Mestre-de-Maldi-es.gif"
    },

    "side_3": {
        "label": "Espíritos Amaldiçoados",
        "style": discord.ButtonStyle.danger,
        "role_id": 1462860618087530549,
        "title": "👹 Forma do Ódio",
        "description": """Espíritos Amaldiçoados são entidades formadas a partir da acumulação contínua de emoções negativas humanas,
como medo, ódio e desespero.

Essas emoções se condensam em energia amaldiçoada, dando origem a manifestações instáveis e frequentemente hostis.
Não seguem lógica racional nem padrões humanos de comportamento.

A simples presença de um espírito amaldiçoado é suficiente para causar instabilidade ambiental e risco elevado à vida humana,
exigindo contenção imediata.""",
        "image": "https://i.ibb.co/wrWxCz4m/Maldi-es.gif"
    },

    "side_4": {
        "label": "Mercenários",
        "style": discord.ButtonStyle.secondary,
        "role_id": 1462860715017896159,
        "title": "🎯 Sem Lealdade",
        "description": """Mercenários são operadores independentes que atuam à margem de qualquer instituição oficial.
Especializam-se na caça de feiticeiros jujutsu e entidades amaldiçoadas, utilizando armamento especializado,
técnicas adaptadas e conhecimento prático adquirido em campo.

Sua atuação não é guiada por doutrinas morais fixas nem por estruturas hierárquicas estáveis.
Contratos, recompensas e sobrevivência definem suas decisões.

Embora desprezados por organizações tradicionais, mercenários cumprem um papel inevitável
em conflitos onde métodos convencionais falham.""",
        "image": "https://i.ibb.co/VprdKc2n/Ca-adores-de-Recompensa.gif"
    }
}

SIDE_ROLE_IDS = [data["role_id"] for data in SIDES.values()]

# ======================
# VIEW PERSISTENTE
# ======================
class ChooseSideView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        for custom_id, data in SIDES.items():
            self.add_item(
                discord.ui.Button(
                    label=data["label"],
                    style=data["style"],
                    custom_id=custom_id
                )
            )

# ======================
# EVENTO DOS BOTÕES
# ======================
@bot.event
async def on_interaction(interaction: discord.Interaction):
    if interaction.type != discord.InteractionType.component:
        return

    custom_id = interaction.data.get("custom_id")
    if custom_id not in SIDES:
        return

    data = SIDES[custom_id]
    member = interaction.user
    guild = interaction.guild

    for role_id in SIDE_ROLE_IDS:
        role = guild.get_role(role_id)
        if role and role in member.roles:
            await member.remove_roles(role)

    new_role = guild.get_role(data["role_id"])
    if new_role:
        await member.add_roles(new_role)

    embed = discord.Embed(
        title=data["title"],
        description=data["description"],
        color=new_role.color if new_role else discord.Color.default()
    )
    embed.set_image(url=data["image"])

    await interaction.response.send_message(embed=embed, ephemeral=True)

# ======================
# COMANDO REGISTRAR (SILENCIOSO FORA)
# ======================
@bot.command(name="registrar")
@commands.has_permissions(administrator=True)
async def registrar(ctx):
    if ctx.channel.id != CANAL_COMANDOS_ID:
        return

    await ctx.send(
        "🔒 **Escolha um lado para liberar o acesso ao servidor:**",
        view=ChooseSideView()
    )

# ======================
# READY
# ======================
@bot.event
async def on_ready():
    bot.add_view(ChooseSideView())
    print(f"Bot conectado como {bot.user}")

# ======================
# START
# ======================
keep_alive()
bot.run(TOKEN)
