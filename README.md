# Send_mail_Python

Script em Python que envia e-mail pelo Gmail.

## Requisitos

- Python 3.6 ou mais novo
- Conta do Gmail com verificação em duas etapas e uma senha de app

## Configuração do Gmail

O Gmail não oferece mais a opção de "app menos seguro", e a senha normal da conta não funciona no script. Use uma senha de app:

1. Ative a verificação em duas etapas na sua Conta do Google.
2. Crie uma senha de app em https://myaccount.google.com/apppasswords. Ela tem 16 caracteres.
3. No `send.py`, coloque o seu e-mail em `EMAIL_ADDRESS` e a senha de app em `EMAIL_PASSWORD`.

Mais detalhes na [ajuda do Gmail](https://support.google.com/mail/answer/185833?hl=pt-br).

> **Atenção:** não envie o `send.py` com a sua senha para o GitHub. Se isso acontecer, revogue a senha de app na sua Conta do Google.

## Como usar

```bash
python send.py destinatario@dominio.com "Assunto" "Texto da mensagem"
```
