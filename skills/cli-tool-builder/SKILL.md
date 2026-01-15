---
name: cli-tool-builder
description: Build command-line interface tools. Use when the user needs to create CLI applications, parse arguments, or build terminal utilities.
---

# CLI Tool Builder

Create powerful command-line interface tools.

## Node.js (Commander)

```javascript
#!/usr/bin/env node
import { Command } from 'commander';
import chalk from 'chalk';

const program = new Command();

program
  .name('myapp')
  .description('A helpful CLI tool')
  .version('1.0.0');

program
  .command('init')
  .description('Initialize a new project')
  .option('-n, --name <name>', 'project name', 'my-project')
  .option('-t, --template <template>', 'template to use', 'default')
  .option('--no-git', 'skip git initialization')
  .action((options) => {
    console.log(chalk.green(`Creating project: ${options.name}`));
    console.log(`Template: ${options.template}`);
    console.log(`Git: ${options.git ? 'yes' : 'no'}`);
  });

program
  .command('deploy <environment>')
  .description('Deploy to environment')
  .option('-f, --force', 'force deployment')
  .action((environment, options) => {
    console.log(`Deploying to ${environment}`);
    if (options.force) {
      console.log(chalk.yellow('Force mode enabled'));
    }
  });

program.parse();
```

## Interactive Prompts (Inquirer)

```javascript
import inquirer from 'inquirer';

async function setupProject() {
  const answers = await inquirer.prompt([
    {
      type: 'input',
      name: 'name',
      message: 'Project name:',
      default: 'my-project',
    },
    {
      type: 'list',
      name: 'template',
      message: 'Select a template:',
      choices: ['React', 'Vue', 'Angular', 'Vanilla'],
    },
    {
      type: 'checkbox',
      name: 'features',
      message: 'Select features:',
      choices: ['TypeScript', 'ESLint', 'Prettier', 'Testing'],
    },
    {
      type: 'confirm',
      name: 'git',
      message: 'Initialize git?',
      default: true,
    },
  ]);

  console.log('Creating project with:', answers);
}
```

## Python (Click)

```python
import click

@click.group()
@click.version_option('1.0.0')
def cli():
    """A helpful CLI tool."""
    pass

@cli.command()
@click.option('--name', '-n', default='my-project', help='Project name')
@click.option('--template', '-t', default='default', help='Template to use')
@click.option('--no-git', is_flag=True, help='Skip git initialization')
def init(name, template, no_git):
    """Initialize a new project."""
    click.echo(click.style(f'Creating project: {name}', fg='green'))
    click.echo(f'Template: {template}')

@cli.command()
@click.argument('environment')
@click.option('--force', '-f', is_flag=True, help='Force deployment')
def deploy(environment, force):
    """Deploy to environment."""
    click.echo(f'Deploying to {environment}')

if __name__ == '__main__':
    cli()
```

## Go (Cobra)

```go
package main

import (
    "fmt"
    "github.com/spf13/cobra"
)

var rootCmd = &cobra.Command{
    Use:   "myapp",
    Short: "A helpful CLI tool",
}

var initCmd = &cobra.Command{
    Use:   "init",
    Short: "Initialize a new project",
    Run: func(cmd *cobra.Command, args []string) {
        name, _ := cmd.Flags().GetString("name")
        fmt.Printf("Creating project: %s\n", name)
    },
}

func init() {
    initCmd.Flags().StringP("name", "n", "my-project", "Project name")
    rootCmd.AddCommand(initCmd)
}

func main() {
    rootCmd.Execute()
}
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Help text | Clear descriptions for commands/options |
| Exit codes | 0 for success, non-zero for errors |
| Colors | Use sparingly, support --no-color |
| Progress | Show progress for long operations |
| Config files | Support .rc files for defaults |
