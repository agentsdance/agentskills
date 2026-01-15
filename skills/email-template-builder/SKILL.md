---
name: email-template-builder
description: Create HTML email templates. Use when the user needs to build responsive email templates, design newsletters, or create transactional emails.
---

# Email Template Builder

Create responsive, cross-client compatible HTML emails.

## Basic Template Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta http-equiv="X-UA-Compatible" content="IE=edge">
  <title>Email Title</title>
  <!--[if mso]>
  <style type="text/css">
    table { border-collapse: collapse; }
  </style>
  <![endif]-->
</head>
<body style="margin: 0; padding: 0; background-color: #f4f4f4;">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
    <tr>
      <td align="center" style="padding: 20px 0;">
        <!-- Email content wrapper -->
        <table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0" style="max-width: 600px; background-color: #ffffff;">

          <!-- Header -->
          <tr>
            <td style="padding: 20px; text-align: center; background-color: #4A90E2;">
              <img src="logo.png" alt="Company" width="150" style="display: block; margin: 0 auto;">
            </td>
          </tr>

          <!-- Content -->
          <tr>
            <td style="padding: 30px 20px;">
              <h1 style="margin: 0 0 20px; font-family: Arial, sans-serif; font-size: 24px; color: #333333;">
                Welcome to Our Service
              </h1>
              <p style="margin: 0 0 15px; font-family: Arial, sans-serif; font-size: 16px; line-height: 1.5; color: #666666;">
                Thank you for signing up! We're excited to have you on board.
              </p>

              <!-- Button -->
              <table role="presentation" cellpadding="0" cellspacing="0" border="0">
                <tr>
                  <td style="border-radius: 4px; background-color: #4A90E2;">
                    <a href="https://example.com" style="display: inline-block; padding: 14px 30px; font-family: Arial, sans-serif; font-size: 16px; color: #ffffff; text-decoration: none;">
                      Get Started
                    </a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding: 20px; text-align: center; background-color: #f8f8f8;">
              <p style="margin: 0; font-family: Arial, sans-serif; font-size: 12px; color: #999999;">
                © 2024 Company Name. All rights reserved.<br>
                <a href="#" style="color: #999999;">Unsubscribe</a>
              </p>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>
</body>
</html>
```

## Responsive Email

```html
<style>
  @media only screen and (max-width: 600px) {
    .wrapper { width: 100% !important; }
    .mobile-hide { display: none !important; }
    .mobile-full { width: 100% !important; display: block !important; }
    .mobile-padding { padding: 10px !important; }
  }
</style>

<table class="wrapper" width="600">
  <tr>
    <td class="mobile-full" width="50%">Column 1</td>
    <td class="mobile-full" width="50%">Column 2</td>
  </tr>
</table>
```

## Email Best Practices

| Practice | Description |
|----------|-------------|
| Use tables | For layout structure |
| Inline styles | Most clients ignore `<style>` |
| System fonts | Arial, Helvetica, sans-serif |
| Alt text | For all images |
| Max width 600px | Standard email width |
| Test everywhere | Gmail, Outlook, Apple Mail |

## Template Variables (Handlebars)

```html
<p>Hello {{name}},</p>
<p>Your order #{{orderId}} has shipped!</p>
{{#each items}}
  <tr>
    <td>{{this.name}}</td>
    <td>${{this.price}}</td>
  </tr>
{{/each}}
```

## Testing Tools

- Litmus - Cross-client testing
- Email on Acid - Preview in clients
- Mail-tester - Spam score check
