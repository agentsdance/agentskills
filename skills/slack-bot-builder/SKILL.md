---
name: slack-bot-builder
description: Build Slack bots and integrations. Use when the user needs to create Slack apps, slash commands, or automated Slack workflows.
---

# Slack Bot Builder

Create Slack bots and integrations.

## Bolt.js Setup

```javascript
import { App } from '@slack/bolt';

const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
  socketMode: true,
  appToken: process.env.SLACK_APP_TOKEN,
});

// Start the app
(async () => {
  await app.start(3000);
  console.log('⚡️ Slack bot is running!');
})();
```

## Slash Commands

```javascript
// Handle /hello command
app.command('/hello', async ({ command, ack, respond }) => {
  await ack();

  await respond({
    text: `Hello, <@${command.user_id}>! 👋`,
    response_type: 'in_channel', // or 'ephemeral'
  });
});

// Interactive command with blocks
app.command('/poll', async ({ command, ack, respond }) => {
  await ack();

  await respond({
    blocks: [
      {
        type: 'section',
        text: { type: 'mrkdwn', text: `*Poll:* ${command.text}` },
      },
      {
        type: 'actions',
        elements: [
          {
            type: 'button',
            text: { type: 'plain_text', text: '👍 Yes' },
            action_id: 'poll_yes',
          },
          {
            type: 'button',
            text: { type: 'plain_text', text: '👎 No' },
            action_id: 'poll_no',
          },
        ],
      },
    ],
  });
});
```

## Message Events

```javascript
// Listen for messages containing "hello"
app.message('hello', async ({ message, say }) => {
  await say(`Hey there <@${message.user}>!`);
});

// Regex matching
app.message(/^(hi|hello|hey)$/i, async ({ message, say }) => {
  await say(`Hello! How can I help you?`);
});

// All messages in a channel
app.event('message', async ({ event, client }) => {
  console.log(`Message: ${event.text}`);
});
```

## Interactive Components

```javascript
// Button click handler
app.action('poll_yes', async ({ body, ack, client }) => {
  await ack();

  await client.chat.postMessage({
    channel: body.channel.id,
    text: `<@${body.user.id}> voted Yes!`,
  });
});

// Modal submission
app.view('feedback_modal', async ({ ack, body, view }) => {
  await ack();

  const feedback = view.state.values.feedback_block.feedback_input.value;
  console.log(`Feedback from ${body.user.id}: ${feedback}`);
});
```

## Opening Modals

```javascript
app.command('/feedback', async ({ command, ack, client }) => {
  await ack();

  await client.views.open({
    trigger_id: command.trigger_id,
    view: {
      type: 'modal',
      callback_id: 'feedback_modal',
      title: { type: 'plain_text', text: 'Feedback' },
      submit: { type: 'plain_text', text: 'Submit' },
      blocks: [
        {
          type: 'input',
          block_id: 'feedback_block',
          element: {
            type: 'plain_text_input',
            action_id: 'feedback_input',
            multiline: true,
          },
          label: { type: 'plain_text', text: 'Your feedback' },
        },
      ],
    },
  });
});
```

## Scheduled Messages

```javascript
// Schedule a message
await client.chat.scheduleMessage({
  channel: 'C1234567890',
  post_at: Math.floor(Date.now() / 1000) + 3600, // 1 hour from now
  text: 'Reminder: Team meeting in 10 minutes!',
});
```
