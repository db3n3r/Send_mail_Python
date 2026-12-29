#importacao dos modulos necessários
import os
import smtplib
import sys
from email.message import EmailMessage

#receber destinatario, assunto e texto por argumento
if len(sys.argv) != 4:
    print("Uso correto:")
    print('python send.py destinatario@dominio.com "Assunto" "Texto da mensagem"')
    sys.exit(1)

destinatario, assunto, texto = sys.argv[1:4]

#configurar e-mail e senha
EMAIL_ADDRESS = 'seuemail@domain.com'
EMAIL_PASSWORD = 'suasenha↑'

#criar e-mail
msg = EmailMessage()
msg['Subject'] = assunto
msg['From'] = EMAIL_ADDRESS
msg['To'] = destinatario
msg.set_content(texto)

#enviar emial
with smtplib.SMTP_SSL('smtp.gmail.com',465) as smtp:
    smtp.login(EMAIL_ADDRESS,EMAIL_PASSWORD)
    smtp.send_message(msg)
