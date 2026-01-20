import discord
from discord.ext import commands

# ======================
# LISTA DE COMANDOS
# ======================
COMANDOS = [
    {
        "nome": "!registrar",
        "descricao": "Exibe os botões para escolher seu lado no servidor (apenas admins)."
    },
    {
        "nome": "!energia",
        "descricao": "Rola sua escala de Energia Amaldiçoada com embed + imagem."
    },
    {
        "nome": "!help",
        "descricao": "Mostra essa lista de comandos na DM do usuário."
    }
]

# ======================
# FUNÇÃO PARA REGISTRAR HELP
# ======================
def registrar_help(bot: commands.Bot):

    # Comando !help
    @bot.command(name="help")
    async def help_cmd(ctx):
        embed = discord.Embed(
            title="📜 Lista de Comandos",
            description="Aqui estão todos os comandos disponíveis:",
            color=discord.Color.purple()
        )

        for cmd in COMANDOS:
            embed.add_field(name=cmd["nome"], value=cmd["descricao"], inline=False)

        try:
            await ctx.author.send(embed=embed)
            await ctx.send("✅ Verifique sua DM com a lista de comandos!")
        except discord.Forbidden:
            await ctx.send("❌ Não consegui enviar DM. Verifique suas configurações de privacidade.")

    # Evento para comando inválido
    @bot.event
    async def on_command_error(ctx, error):
        if isinstance(error, commands.CommandNotFound):
            embed = discord.Embed(
                title="❌ Comando não encontrado",
                description=f"O comando que você digitou não existe. Segue a lista de comandos disponíveis:",
                color=discord.Color.red()
            )

            for cmd in COMANDOS:
                embed.add_field(name=cmd["nome"], value=cmd["descricao"], inline=False)

            try:
                await ctx.author.send(embed=embed)
                await ctx.send("✅ Comando não encontrado. Verifique sua DM com a lista de comandos!")
            except discord.Forbidden:
                await ctx.send("❌ Não consegui enviar DM. Verifique suas configurações de privacidade.")
