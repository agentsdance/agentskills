---
name: vscode-extension-builder
description: Build VS Code extensions. Use when the user needs to create editor extensions, add custom commands, or extend VS Code functionality.
---

# VS Code Extension Builder

Create Visual Studio Code extensions.

## Project Setup

```bash
# Install generator
npm install -g yo generator-code

# Generate extension
yo code

# Choose options:
# - Type: New Extension (TypeScript)
# - Name: my-extension
# - Description: My VS Code extension
```

## Basic Extension Structure

```
my-extension/
├── package.json        # Extension manifest
├── src/
│   └── extension.ts    # Main entry point
├── .vscode/
│   └── launch.json     # Debug configuration
└── tsconfig.json
```

## package.json (Manifest)

```json
{
  "name": "my-extension",
  "displayName": "My Extension",
  "version": "1.0.0",
  "engines": { "vscode": "^1.85.0" },
  "categories": ["Other"],
  "activationEvents": [],
  "main": "./out/extension.js",
  "contributes": {
    "commands": [
      {
        "command": "myExtension.helloWorld",
        "title": "Hello World"
      }
    ],
    "keybindings": [
      {
        "command": "myExtension.helloWorld",
        "key": "ctrl+shift+h",
        "mac": "cmd+shift+h"
      }
    ],
    "configuration": {
      "title": "My Extension",
      "properties": {
        "myExtension.greeting": {
          "type": "string",
          "default": "Hello",
          "description": "Greeting message"
        }
      }
    }
  }
}
```

## Extension Code

```typescript
import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
  console.log('Extension activated');

  // Register command
  let disposable = vscode.commands.registerCommand(
    'myExtension.helloWorld',
    () => {
      const config = vscode.workspace.getConfiguration('myExtension');
      const greeting = config.get<string>('greeting', 'Hello');
      vscode.window.showInformationMessage(`${greeting} World!`);
    }
  );

  context.subscriptions.push(disposable);

  // Register text document change listener
  vscode.workspace.onDidChangeTextDocument((event) => {
    console.log('Document changed:', event.document.fileName);
  });

  // Status bar item
  const statusBar = vscode.window.createStatusBarItem(
    vscode.StatusBarAlignment.Right,
    100
  );
  statusBar.text = '$(heart) My Extension';
  statusBar.command = 'myExtension.helloWorld';
  statusBar.show();
  context.subscriptions.push(statusBar);
}

export function deactivate() {}
```

## Common APIs

```typescript
// Show quick pick
const choice = await vscode.window.showQuickPick(['Option 1', 'Option 2']);

// Show input box
const input = await vscode.window.showInputBox({ prompt: 'Enter value' });

// Get active editor
const editor = vscode.window.activeTextEditor;
if (editor) {
  const text = editor.document.getText();
  const selection = editor.selection;
}

// Insert text
await editor.edit((builder) => {
  builder.insert(new vscode.Position(0, 0), 'New text');
});

// Create diagnostic (error/warning)
const diagnostics = vscode.languages.createDiagnosticCollection('myExt');
```

## Publishing

```bash
# Install vsce
npm install -g @vscode/vsce

# Package
vsce package

# Publish
vsce publish
```
