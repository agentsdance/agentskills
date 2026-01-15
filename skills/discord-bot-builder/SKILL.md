---
name: discord-bot-builder
description: Build Discord bots. Use when the user needs to create Discord applications, handle commands, or automate Discord server tasks.
---

# Discord Bot Builder

Create Discord bots with discord.js.

## Setup

```javascript
import { Client, GatewayIntentBits, Events, SlashCommandBuilder, REST, Routes } from 'discord.js';

const client = new Client({
  intents: [
    GatewayIntentBits.Guilds,
    GatewayIntentBits.GuildMessages,
    GatewayIntentBits.MessageContent,
  ],
});

client.once(Events.ClientReady, (c) => {
  console.log(`Ready! Logged in as ${c.user.tag}`);
});

client.login(process.env.DISCORD_TOKEN);
```

## Slash Commands

### Register Commands

```javascript
const commands = [
  new SlashCommandBuilder()
    .setName('ping')
    .setDescription('Replies with Pong!'),

  new SlashCommandBuilder()
    .setName('user')
    .setDescription('Get user info')
    .addUserOption(option =>
      option.setName('target')
        .setDescription('The user to get info about')
        .setRequired(true)),

  new SlashCommandBuilder()
    .setName('poll')
    .setDescription('Create a poll')
    .addStringOption(option =>
      option.setName('question')
        .setDescription('The poll question')
        .setRequired(true))
    .addStringOption(option =>
      option.setName('options')
        .setDescription('Comma-separated options')
        .setRequired(true)),
];

const rest = new REST().setToken(process.env.DISCORD_TOKEN);

// Register commands
await rest.put(
  Routes.applicationGuildCommands(CLIENT_ID, GUILD_ID),
  { body: commands.map(c => c.toJSON()) }
);
```

### Handle Commands

```javascript
client.on(Events.InteractionCreate, async (interaction) => {
  if (!interaction.isChatInputCommand()) return;

  switch (interaction.commandName) {
    case 'ping':
      await interaction.reply('Pong! 🏓');
      break;

    case 'user':
      const user = interaction.options.getUser('target');
      await interaction.reply(`User: ${user.tag}\nID: ${user.id}`);
      break;

    case 'poll':
      const question = interaction.options.getString('question');
      const options = interaction.options.getString('options').split(',');
      const emojis = ['1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣'];

      const pollText = options
        .map((opt, i) => `${emojis[i]} ${opt.trim()}`)
        .join('\n');

      const message = await interaction.reply({
        content: `**Poll: ${question}**\n\n${pollText}`,
        fetchReply: true,
      });

      for (let i = 0; i < options.length; i++) {
        await message.react(emojis[i]);
      }
      break;
  }
});
```

## Message Events

```javascript
client.on(Events.MessageCreate, async (message) => {
  if (message.author.bot) return;

  // Keyword response
  if (message.content.toLowerCase() === 'hello') {
    await message.reply('Hello there! 👋');
  }

  // Mention response
  if (message.mentions.has(client.user)) {
    await message.reply('You mentioned me!');
  }
});
```

## Embeds

```javascript
import { EmbedBuilder } from 'discord.js';

const embed = new EmbedBuilder()
  .setColor(0x0099FF)
  .setTitle('Server Info')
  .setDescription('Information about this server')
  .setThumbnail(interaction.guild.iconURL())
  .addFields(
    { name: 'Members', value: `${interaction.guild.memberCount}`, inline: true },
    { name: 'Created', value: interaction.guild.createdAt.toDateString(), inline: true },
  )
  .setTimestamp();

await interaction.reply({ embeds: [embed] });
```

## Buttons & Select Menus

```javascript
import { ActionRowBuilder, ButtonBuilder, ButtonStyle } from 'discord.js';

const row = new ActionRowBuilder()
  .addComponents(
    new ButtonBuilder()
      .setCustomId('approve')
      .setLabel('Approve')
      .setStyle(ButtonStyle.Success),
    new ButtonBuilder()
      .setCustomId('deny')
      .setLabel('Deny')
      .setStyle(ButtonStyle.Danger),
  );

await interaction.reply({ content: 'Please approve:', components: [row] });

// Handle button click
client.on(Events.InteractionCreate, async (interaction) => {
  if (!interaction.isButton()) return;

  if (interaction.customId === 'approve') {
    await interaction.update({ content: 'Approved!', components: [] });
  }
});
```
