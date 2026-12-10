# Nitarle Guedes Advocacia — site

Site de www.nitarleguedesadv.com.br (página única, estática) feito pela RISE.

- `index.html` — a página. O formulário abre o WhatsApp dela no último passo e entrega o contato ao Capta.
- `img/` — fotos.
- `api/nitarle-lead.js` — recebe o formulário e repassa ao espaço `nitarle-guedes` no Capta.
  Precisa da variável `CAPTA_NITARLE_INGEST_TOKEN` no projeto da Vercel.
- Mudou pergunta ou opção do formulário? Mudar também em `api/nitarle-lead.js` e nas perguntas do espaço no Capta.
- A mensagem pronta do WhatsApp começa com "Vim pelo site": o Capta usa esse trecho para reconhecer o contato.

Hospedagem: Vercel, projeto `nitarleguedes`. Publicar = enviar para a branch `main`.
