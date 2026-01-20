# 🪙 Kogane — Discord Bot

Kogane é um bot de Discord temático inspirado no universo de Jujutsu, projetado para imersão narrativa, organização de facções e sistemas de progressão energética.
Ele atua como um sistema de registro, roletagem de energia amaldiçoada e controle de acesso, mantendo o servidor limpo, estruturado e funcional.

✨ Funcionalidades Principais
🔐 Registro de Facção (Mensagem Fixa)

Sistema de escolha de lado via botões interativos

Facções disponíveis:

🧙‍♂️ Feiticeiros Jujutsu

📿 Mestres das Maldições

👹 Espíritos Amaldiçoados

🎯 Mercenários (Caçadores)

Usuários podem trocar de facção a qualquer momento

Sistema persistente (funciona mesmo após reinício do bot)

⚡ Sistema de Energia Amaldiçoada

Comando !energia

Roletagem baseada em probabilidade real

Escalas energéticas imersivas:

Ⅰ — Eco Residual

Ⅱ — Fluxo Estável

Ⅲ — Convergência Ativa

Ⅳ — Núcleo Dominante

Ⅴ — Aberração da Natureza (extremamente raro)

Cada resultado gera:

Embed completo

Descrição narrativa detalhada

Imagem temática exclusiva

Limite de usos por usuário

🧭 Controle Inteligente de Canais

O bot só responde nos canais autorizados

Totalmente silencioso fora deles

Separação clara por função:

Canal de registro

Canais de energia

Canal de comandos

Evita flood e uso indevido

🔄 Alta Disponibilidade (Keep Alive)

Sistema de keep alive com Flask

Compatível com Render (plano gratuito)

Integração com UptimeRobot

Mantém o bot online 24h

🧱 Estrutura do Projeto
kogane/
│
├── main.py          # Arquivo principal do bot
├── energia.py       # Sistema de roletagem de energia
├── help.py          # Comando de ajuda
├── keep_alive.py    # Sistema de keep alive
├── key.py           # Token do bot (não versionar)
├── requirements.txt # Dependências
└── README.md

📦 Dependências

Arquivo requirements.txt:

discord.py==2.3.2
flask


⚠️ O Flask é necessário apenas se você estiver usando keep alive em hospedagem gratuita.

🚀 Como Executar Localmente

Instale as dependências:

pip install -r requirements.txt


Execute o bot:

python main.py

☁️ Deploy no Render (Resumo)

Build Command

pip install -r requirements.txt


Start Command

python main.py


Configure o UptimeRobot para pingar:

https://seu-app.onrender.com/

🧠 Filosofia do Projeto

Kogane foi desenvolvido com foco em:

Imersão narrativa

Código modular e limpo

Controle total de interações

Escalabilidade futura

Zero poluição visual no servidor

O bot não reage onde não deve, não envia mensagens desnecessárias e mantém coerência temática em todas as suas respostas.

🛡️ Boas Práticas

Nunca exponha o TOKEN

Não versionar o key.py

Use IDs fixos de canais e cargos

Fixe versões no requirements.txt

🪙 Kogane

“Nem toda energia pode ser medida. Nem todo poder deve ser contido.”
