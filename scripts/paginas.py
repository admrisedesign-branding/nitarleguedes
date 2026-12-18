# Gera as páginas por tema (SEO) a partir do conteúdo abaixo.
# Rodar: python3 scripts/paginas.py  → cria <slug>/index.html e atualiza sitemap.xml
import json, os, html, datetime

SITE = 'https://www.nitarleguedesadv.com.br'
HOJE = datetime.date.today().isoformat()

PAGINAS = [
  dict(
    slug='progressao-funcional-professor',
    grupo='Servidor público',
    titulo='Progressão funcional de professor em Manaus',
    desc='Professor concursado em Manaus e no Amazonas parado no mesmo nível da carreira? Entenda a progressão funcional e veja se vale analisar o seu caso.',
    h1='Professor concursado e sempre no <em>mesmo nível</em>?',
    lead='Muitos professores da rede estadual e municipal cumprem o tempo e os requisitos do plano de carreira, mas a progressão não aparece no contracheque. Às vezes por atraso, às vezes porque ninguém pediu.',
    secoes=[
      ('O que é a progressão funcional', 'É a mudança de nível ou de classe dentro da carreira, prevista no plano de cargos do professor. Ela costuma depender de tempo de serviço, de avaliação de desempenho ou de títulos, como pós-graduação, mestrado e doutorado. Cada rede, estadual ou municipal, tem a sua regra.'),
      ('Sinais de que vale olhar o seu caso', '<ul><li>Você tem muitos anos de sala de aula e continua no mesmo nível.</li><li>Concluiu uma pós-graduação e o salário não mudou.</li><li>Colegas que entraram junto com você já progrediram.</li><li>Fez o pedido na secretaria e não teve resposta.</li></ul>'),
      ('O que separar para a análise', 'Os últimos contracheques, a portaria ou o termo de posse, os certificados de cursos e, se tiver, o protocolo de pedidos feitos à secretaria. Se não tiver tudo, não tem problema: a análise começa com o que você tem.'),
      ('Diferenças de anos anteriores', 'Quando a progressão era devida e não foi aplicada, pode ser possível pedir também as diferenças dos últimos anos. Isso depende das datas e das regras da sua carreira, por isso cada caso é analisado individualmente.'),
    ],
    faq=[
      ('Professor do município e do estado têm a mesma regra?', 'Não. A rede estadual e a municipal têm planos de carreira próprios. A análise começa por saber em qual rede você está.'),
      ('Preciso ir ao escritório para a primeira conversa?', 'Não. O primeiro contato é pelo site e pelo WhatsApp, e quem responde é a própria advogada.'),
      ('Ainda estou em estágio probatório. Posso pedir?', 'Depende do que a sua carreira prevê para esse período. Vale contar o seu caso para entender.'),
    ]),
  dict(
    slug='gratificacao-de-curso-militar',
    grupo='Servidor público',
    titulo='Gratificação de curso para militares no Amazonas',
    desc='Militar que terminou pós-graduação, mestrado ou doutorado e a gratificação de curso nunca apareceu no contracheque? Veja se vale analisar o seu caso.',
    h1='Terminou o curso e a gratificação <em>nunca apareceu</em>?',
    lead='Militares que concluíram pós-graduação, mestrado ou doutorado podem ter direito a uma gratificação pelo curso. Muita gente nem sabe que pode pedir, ou pediu e ficou sem resposta.',
    secoes=[
      ('Quem costuma ter esse direito', 'Militares estaduais que concluíram cursos reconhecidos, dentro do que a legislação da carreira prevê. O tipo de curso, a carga horária e a data de conclusão fazem diferença, por isso vale olhar o certificado com atenção.'),
      ('Sinais de que vale olhar o seu caso', '<ul><li>Você tem o certificado do curso e o valor não entrou no contracheque.</li><li>Entrou com um percentual menor do que o esperado.</li><li>Pediu administrativamente e o pedido parou.</li></ul>'),
      ('O que separar para a análise', 'O certificado ou diploma do curso, os últimos contracheques e, se tiver, o protocolo do pedido feito na corporação.'),
      ('Valores de meses anteriores', 'Se a gratificação era devida desde a conclusão do curso, pode ser possível pedir também os valores atrasados. Cada caso é analisado individualmente.'),
    ],
    faq=[
      ('Curso feito a distância conta?', 'Depende do reconhecimento do curso e do que a regra da carreira exige. Mande o certificado que a advogada analisa.'),
      ('Estou na reserva. Ainda posso pedir?', 'Em alguns casos, sim, principalmente sobre valores do período em atividade. Vale contar o seu caso.'),
    ]),
  dict(
    slug='progressao-servidor-saude',
    grupo='Servidor público',
    titulo='Progressão para servidores da saúde em Manaus',
    desc='Enfermeiro, técnico de enfermagem ou outro servidor da saúde concursado em Manaus que cumpriu o tempo e não progrediu na carreira? Entenda e conte o seu caso.',
    h1='Cumpriu o tempo na saúde e a carreira <em>não andou</em>?',
    lead='Enfermagem, técnicos e demais carreiras da saúde concursadas têm planos de carreira com progressões. Quando elas não são aplicadas, a diferença aparece todo mês no contracheque.',
    secoes=[
      ('Quem pode ter esse direito', 'Servidores concursados da saúde, do estado ou do município, que cumpriram o tempo e os requisitos previstos no plano de carreira e continuam no mesmo nível.'),
      ('O que separar para a análise', 'Os últimos contracheques, o termo de posse, certificados de cursos e qualquer protocolo de pedido feito ao órgão.'),
      ('Diferenças de anos anteriores', 'Quando a progressão era devida, pode ser possível pedir também as diferenças dos últimos anos, conforme as datas do seu caso.'),
    ],
    faq=[
      ('Sou técnico de enfermagem. Também entra?', 'Sim, a análise vale para as carreiras da saúde em geral. O que muda é a regra do seu plano de cargos.'),
      ('Trabalho em dois vínculos. Posso pedir nos dois?', 'Cada vínculo tem a sua própria carreira. A análise olha cada um separadamente.'),
    ]),
  dict(
    slug='conta-de-luz-alta-corte-de-energia',
    grupo='Consumidor',
    titulo='Conta de luz alta e corte de energia em Manaus',
    desc='Conta de luz absurda, cobrança que você não reconhece ou energia cortada mesmo com a conta paga em Manaus? Entenda os seus direitos como consumidor.',
    h1='Conta de luz <em>absurda</em> ou energia cortada sem motivo?',
    lead='Conta que de repente vem com o dobro do valor, cobrança de consumo que você não teve ou corte de energia com a conta em dia são problemas comuns. O consumidor tem direitos nessas situações.',
    secoes=[
      ('O que fazer primeiro', '<ul><li>Compare a conta com as dos últimos meses.</li><li>Reclame na Amazonas Energia e anote o protocolo.</li><li>Guarde contas, comprovantes e fotos do medidor.</li><li>Se não resolver, conte o seu caso.</li></ul>'),
      ('Situações mais comuns', '<ul><li>Conta muito acima da média dos últimos meses, sem mudança no seu consumo.</li><li>Cobrança de "recuperação de consumo" ou multa que você não entende.</li><li>Energia cortada com a conta paga ou sem aviso.</li><li>Demora para religar depois do pagamento.</li></ul>'),
      ('O que o Código de Defesa do Consumidor diz', 'Quem paga uma cobrança indevida pode ter direito à devolução, e em alguns casos em dobro. Um corte indevido também pode gerar indenização por danos morais. Tudo depende das provas e de como aconteceu.'),
      ('O que separar para a análise', 'As últimas contas de luz, os comprovantes de pagamento, fotos do medidor se tiver, e os protocolos de atendimento com a empresa.'),
    ],
    faq=[
      ('Vale a pena reclamar antes na empresa?', 'Sim. O protocolo do atendimento ajuda a mostrar que você tentou resolver. Guarde o número.'),
      ('Já paguei a conta alta. Ainda dá para pedir?', 'Pode dar, sim. Pagar não significa concordar. Conte o seu caso.'),
      ('Serve também para conta de água?', 'Sim. Água, luz, telefone e internet seguem a mesma lógica de defesa do consumidor.'),
    ]),
  dict(
    slug='nome-negativado-indevidamente',
    grupo='Consumidor',
    titulo='Nome negativado indevidamente no SPC ou Serasa em Manaus',
    desc='Seu nome foi para o SPC ou Serasa por uma dívida que não era sua, ou que já estava paga? Entenda o que fazer e conte o seu caso a uma advogada em Manaus.',
    h1='Nome no Serasa por uma dívida que <em>não era sua</em>?',
    lead='Ter o nome negativado sem dever trava crédito, compras e até oportunidades de emprego. Quando a negativação é indevida, o consumidor pode pedir a retirada e, conforme o caso, indenização por danos morais.',
    secoes=[
      ('O que fazer primeiro', '<ul><li>Consulte o seu CPF de graça no app do Serasa ou do SPC e tire um print.</li><li>Junte o comprovante, se a dívida já estava paga.</li><li>Não pague uma dívida que não é sua só para limpar o nome antes de conversar.</li></ul>'),
      ('Quando a negativação pode ser indevida', '<ul><li>A dívida já estava paga.</li><li>Você nunca contratou aquele serviço ou produto.</li><li>A dívida é de outra pessoa ou de um golpe com os seus dados.</li><li>Você não foi avisado antes da inclusão.</li></ul>'),
      ('O que separar para a análise', 'A consulta do seu CPF no Serasa ou SPC mostrando a dívida, os comprovantes de pagamento, se houver, e qualquer conversa ou protocolo com a empresa.'),
      ('O que pode ser pedido', 'A retirada do nome dos cadastros e, quando a negativação foi indevida, uma indenização pelos danos. Cada caso é analisado individualmente.'),
    ],
    faq=[
      ('Como consulto se meu nome está negativado?', 'Pelo site ou aplicativo do Serasa e do SPC, de graça, com o seu CPF. Tire um print da consulta.'),
      ('A dívida é antiga. Ainda dá para resolver?', 'Pode dar. A data da dívida e da negativação importa, por isso vale mandar a consulta para análise.'),
    ]),
  dict(
    slug='desconto-indevido-banco-emprestimo',
    grupo='Consumidor',
    titulo='Desconto indevido no banco e empréstimo não contratado em Manaus',
    desc='Desconto que você não autorizou, tarifa estranha ou empréstimo que você não pediu na sua conta ou aposentadoria? Entenda os seus direitos e conte o seu caso.',
    h1='Desconto no banco que você <em>não autorizou</em>?',
    lead='Tarifas que aparecem sem explicação, seguros que você não contratou, cartão consignado ou empréstimo que você nunca pediu. Quando o desconto é indevido, é possível pedir que pare e que o valor volte.',
    secoes=[
      ('O que fazer primeiro', '<ul><li>Baixe os extratos dos últimos meses e marque os descontos que você não reconhece.</li><li>Reclame no banco e anote o protocolo.</li><li>Não assine nenhum acordo antes de entender o que está assinando.</li></ul>'),
      ('Situações mais comuns', '<ul><li>Empréstimo ou cartão consignado que você não contratou.</li><li>Seguro, pacote de tarifas ou serviço que aparece todo mês sem você ter pedido.</li><li>Desconto no salário, na aposentadoria ou na pensão que você não reconhece.</li></ul>'),
      ('O que o Código de Defesa do Consumidor diz', 'O valor cobrado indevidamente pode ser devolvido, em alguns casos em dobro, e conforme a situação pode haver indenização.'),
      ('O que separar para a análise', 'Os extratos bancários ou o contracheque com os descontos, o contrato se o banco tiver mandado, e os protocolos de reclamação.'),
    ],
    faq=[
      ('Preciso cancelar o cartão ou a conta antes?', 'Não precisa. Primeiro conte o caso; a advogada orienta o melhor passo.'),
      ('O desconto é pequeno. Vale a pena?', 'Descontos pequenos todo mês somam muito em alguns anos. Vale analisar.'),
    ]),
  dict(
    slug='desconto-indevido-inss-aposentadoria',
    grupo='Consumidor',
    titulo='Desconto indevido no INSS e na aposentadoria em Manaus',
    desc='Apareceu desconto no seu benefício do INSS que você não autorizou, ou um empréstimo consignado que você não pediu? Veja o que fazer e conte o seu caso.',
    h1='Desconto na aposentadoria que você <em>não autorizou</em>?',
    lead='Mensalidade de associação, seguro, cartão consignado ou empréstimo que o aposentado nunca pediu: esses descontos aparecem no extrato do INSS e diminuem o benefício todo mês. Quando o desconto é indevido, é possível pedir que pare e que o valor volte.',
    secoes=[
      ('O que fazer primeiro', '<ul><li>Entre no Meu INSS (aplicativo ou site) e baixe o extrato de pagamento e o extrato de empréstimos.</li><li>Anote o nome de quem está descontando e desde quando.</li><li>Não assine nada nem passe dados por telefone para quem diz que vai "cancelar" o desconto.</li><li>Guarde tudo e conte o seu caso.</li></ul>'),
      ('Situações mais comuns', '<ul><li>Mensalidade de associação ou sindicato que você nunca autorizou.</li><li>Empréstimo consignado ou cartão de crédito consignado que você não contratou.</li><li>Seguro ou serviço cobrado direto no benefício.</li></ul>'),
      ('O que pode ser pedido', 'A suspensão do desconto, a devolução do que foi descontado, em alguns casos em dobro, e, conforme a situação, indenização por danos morais. Cada caso é analisado individualmente.'),
      ('O que separar para a análise', 'O extrato de pagamento e o extrato de empréstimos do Meu INSS, um documento com foto e, se tiver, protocolos de reclamação.'),
    ],
    faq=[
      ('Quem pode pedir por um parente idoso?', 'O próprio aposentado ou pensionista, ou alguém que ele indique. Pode me procurar junto com ele.'),
      ('O desconto é antigo. Ainda dá para pedir?', 'Pode dar. As datas importam, por isso vale mandar o extrato para análise.'),
      ('Também atende pensionista?', 'Sim. A análise vale para aposentados e pensionistas do INSS.'),
    ]),
  dict(
    slug='processar-amazonas-energia',
    grupo='Consumidor',
    titulo='Como reclamar ou processar a Amazonas Energia',
    desc='Conta de luz alta sem motivo, cobrança que você não reconhece ou energia cortada em Manaus? Veja onde reclamar, o que juntar e quando vale procurar uma advogada.',
    h1='Problema com a Amazonas Energia? <em>Veja o que fazer.</em>',
    lead='Conta que dobra de um mês para o outro, cobrança de "recuperação de consumo", corte com a conta paga ou demora para religar. Antes de pagar ou desistir, vale saber o que você pode fazer.',
    secoes=[
      ('Onde reclamar primeiro', '<ul><li>Registre a reclamação na Amazonas Energia (aplicativo, site ou telefone) e anote o número do protocolo.</li><li>Se não resolver, você pode reclamar na Aneel e no Procon.</li><li>Guarde as contas, os comprovantes e os protocolos: eles são a sua prova.</li></ul>'),
      ('Quando vale procurar uma advogada', 'Quando a empresa não resolve, quando a cobrança é alta, quando houve corte indevido ou quando você está sendo cobrado por um consumo que não teve. Nesses casos pode ser possível pedir a revisão da conta, a devolução do que foi pago a mais, em alguns casos em dobro, e indenização.'),
      ('O que separar para a análise', 'As últimas contas, os comprovantes de pagamento, fotos do medidor, os protocolos e, se houve corte, a data e quanto tempo você ficou sem energia.'),
    ],
    faq=[
      ('Preciso pagar a conta enquanto reclamo?', 'Depende do caso. Conte a sua situação antes de decidir, para não correr risco de corte.'),
      ('Cortaram a minha energia com a conta paga. E agora?', 'Guarde o comprovante, registre a reclamação e me conte o caso. Corte indevido pode gerar indenização.'),
      ('Precisa ir a algum lugar?', 'Não. O primeiro contato é pelo site e pelo WhatsApp.'),
    ]),
  dict(
    slug='falta-de-agua-aguas-de-manaus',
    grupo='Consumidor',
    titulo='Falta de água e cobrança da Águas de Manaus',
    desc='Falta de água frequente, conta de água alta ou cobrança indevida da Águas de Manaus? Entenda os seus direitos como consumidor e conte o seu caso.',
    h1='Falta água toda semana e a conta <em>continua vindo</em>?',
    lead='Falta de água repetida, conta alta sem explicação, cobrança de esgoto onde não tem esgoto ou corte com a conta paga. Água é serviço essencial, e o consumidor tem direitos.',
    secoes=[
      ('Situações mais comuns', '<ul><li>Falta de água frequente ou por muitos dias seguidos.</li><li>Conta muito acima da média sem mudança no consumo.</li><li>Cobrança de esgoto em rua sem rede de esgoto.</li><li>Corte com a conta paga ou sem aviso.</li></ul>'),
      ('O que fazer primeiro', 'Registre cada falta de água ou cobrança errada na Águas de Manaus e anote o protocolo. Tire fotos e anote as datas. Esse registro é a prova mais importante.'),
      ('O que pode ser pedido', 'Conforme o caso, a revisão da conta, a devolução do que foi cobrado a mais, em alguns casos em dobro, e indenização quando a falha no serviço causa prejuízo. Cada caso é analisado individualmente.'),
    ],
    faq=[
      ('Uma falta de água rápida já dá direito a algo?', 'Nem sempre. O que pesa é a frequência, a duração e o prejuízo. Por isso vale anotar tudo.'),
      ('Moro de aluguel. Posso reclamar?', 'Sim, se a conta está no seu nome ou se você é quem usa o serviço. Conte o seu caso.'),
    ]),
  dict(
    slug='cobranca-indevida-operadora',
    grupo='Consumidor',
    titulo='Cobrança indevida de operadora de telefone e internet em Manaus',
    desc='Cobrança de plano que você não contratou, multa de cancelamento indevida ou internet que não funciona? Veja o que fazer contra Claro, Vivo, TIM ou outra operadora.',
    h1='Operadora cobrando o que você <em>não contratou</em>?',
    lead='Serviço adicional que aparece na fatura, multa para cancelar, plano que muda sozinho ou internet que fica dias sem funcionar. Quando a cobrança é indevida, o valor pode voltar.',
    secoes=[
      ('O que fazer primeiro', '<ul><li>Reclame na operadora e anote o protocolo.</li><li>Se não resolver, registre no consumidor.gov.br ou na Anatel.</li><li>Guarde as faturas e prints das conversas.</li></ul>'),
      ('O que pode ser pedido', 'O cancelamento da cobrança, a devolução do que foi pago a mais, em alguns casos em dobro, e indenização quando há negativação ou falha grave no serviço.'),
      ('O que separar para a análise', 'As faturas, os protocolos, prints de conversas e, se o seu nome foi negativado, a consulta no Serasa ou SPC.'),
    ],
    faq=[
      ('Vale para Claro, Vivo e TIM?', 'Sim, e para qualquer outra operadora de telefone, internet ou TV.'),
      ('Cancelei e continuam cobrando. E agora?', 'Guarde o protocolo do cancelamento e conte o seu caso. Cobrança depois do cancelamento costuma ser indevida.'),
    ])
]

def esc(s): return html.escape(s, quote=True)

CSS = """:root{--ink:#12201C;--ink2:#3C4A45;--mute:#5E6A65;--paper:#F5F1E9;--paper2:#ECE5D8;--jade:#1E6B58;--jade2:#2C8A72;--mint:#D3E9DF;--amber:#E9A23B;--line:rgba(18,32,28,.12)}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Manrope,system-ui,sans-serif;color:var(--ink);background:var(--paper);line-height:1.6;-webkit-text-size-adjust:100%}
a{color:inherit}
.wrap{width:min(860px,100% - 40px);margin:0 auto}
header{padding:22px 0;border-bottom:1px solid var(--line)}
header .wrap{display:flex;justify-content:space-between;align-items:center;gap:16px}
.logo{font-weight:800;text-decoration:none;font-size:17px}.logo span{color:var(--jade)}
.btn{display:inline-flex;align-items:center;gap:10px;font:700 16px Manrope,sans-serif;padding:15px 24px;border-radius:999px;background:var(--ink);color:var(--paper);text-decoration:none;transition:background .2s,transform .2s}
.btn:hover{background:var(--jade);transform:translateY(-2px)}
.btn.sm{padding:10px 18px;font-size:14px}
.crumb{font-size:13px;color:var(--mute);margin:34px 0 14px}.crumb a{text-decoration:none}.crumb a:hover{color:var(--jade)}
.eyebrow{font-size:12.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--jade)}
h1{font-size:clamp(32px,5.4vw,52px);line-height:1.08;letter-spacing:-.02em;margin:10px 0 18px;font-weight:800}
h1 em{font-style:normal;color:var(--jade)}
.lead{font-size:19px;color:var(--ink2);max-width:680px}
.cta{margin:26px 0 8px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}.cta small{color:var(--mute)}
section{padding:30px 0;border-top:1px solid var(--line)}
section:first-of-type{border-top:0}
h2{font-size:24px;line-height:1.25;margin-bottom:10px;letter-spacing:-.01em}
section p,section li{font-size:17px;color:var(--ink2)}
section ul{padding-left:20px}section li{margin:6px 0}
.faq details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 20px;margin:10px 0}
.faq summary{font-weight:700;cursor:pointer;font-size:17px}.faq details p{margin-top:8px}
.fim{background:var(--ink);color:var(--paper);border-radius:28px;padding:34px;margin:30px 0}
.fim h2{color:var(--paper)}.fim p{color:#C9D3CF;margin-bottom:18px}
.fim .btn{background:var(--paper);color:var(--ink)}.fim .btn:hover{background:var(--amber)}
.outros{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px;margin-top:12px}
.outros a{display:block;padding:14px 16px;border-radius:14px;background:var(--paper2);text-decoration:none;font-weight:600;font-size:15px}.outros a:hover{background:var(--mint)}
footer{padding:40px 0 60px;font-size:14px;color:var(--mute)}footer b{color:var(--ink)}"""

def pagina(p):
    url = f"{SITE}/{p['slug']}/"
    texto = lambda s: html.unescape(__import__('re').sub(r'<[^>]+>', ' ', s)).strip()
    ld = [
      {"@context":"https://schema.org","@type":"LegalService","name":"Nitarle Guedes Advocacia","url":SITE+"/","telephone":"+55 92 98129-4343",
       "areaServed":{"@type":"City","name":"Manaus"},"address":{"@type":"PostalAddress","addressLocality":"Manaus","addressRegion":"AM","addressCountry":"BR"},
       "openingHours":"Mo-Fr 08:00-16:00","image":SITE+"/img/nitarle-sobre.jpg"},
      {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]},
      {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Início","item":SITE+"/"},
        {"@type":"ListItem","position":2,"name":p['titulo'],"item":url}]}
    ]
    secs = ''.join(f"<section><h2>{esc(t)}</h2>{c if c.startswith('<') else '<p>'+esc(c)+'</p>'}</section>" for t,c in p['secoes'])
    faq = ''.join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q,a in p['faq'])
    outros = ''.join(f"<a href=\"/{o['slug']}/\">{esc(o['titulo'].replace(' em Manaus','').replace(' no Amazonas',''))}</a>" for o in PAGINAS if o['slug']!=p['slug'])
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PVW5FR3X"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());</script>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(p['titulo'])} · Nitarle Guedes Advocacia</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(p['titulo'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}"><meta property="og:type" content="article">
<meta property="og:image" content="{SITE}/img/nitarle-sobre.jpg">
<meta name="theme-color" content="#12201C">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap"><a class="logo" href="/">Nitarle Guedes <span>Advocacia</span></a><a class="btn sm" href="/#contato" data-cta>Contar o meu caso</a></div></header>
<main class="wrap">
  <nav class="crumb"><a href="/">Início</a> › {esc(p['grupo'])}</nav>
  <div class="eyebrow">{esc(p['grupo'])} · Manaus</div>
  <h1>{p['h1']}</h1>
  <p class="lead">{esc(p['lead'])}</p>
  <div class="cta"><a class="btn" href="/#contato" data-cta>Contar o meu caso <span>→</span></a><small>Quem responde é a própria advogada.</small></div>
  {secs}
  <section class="faq"><h2>Perguntas frequentes</h2>{faq}</section>
  <div class="fim"><h2>Me conta o seu caso</h2><p>Você preenche em poucos minutos, eu analiso e te explico o caminho, sem juridiquês. Atendimento em Manaus, de segunda a sexta, das 8h às 16h.</p><a class="btn" href="/#contato" data-cta>Contar o meu caso →</a></div>
  <section><h2>Outros temas</h2><div class="outros">{outros}</div></section>
</main>
<footer><div class="wrap"><b>Nitarle Guedes Silva de Sá</b> · Advogada · OAB/AM 18.153 · Manaus, Amazonas<br>Conteúdo informativo. Cada caso é analisado individualmente.</div></footer>
<script>document.querySelectorAll('[data-cta]').forEach(a=>a.addEventListener('click',()=>{{try{{gtag('event','clique_contar_caso',{{pagina:'{p['slug']}'}})}}catch(e){{}}}}));</script>
</body>
</html>
"""

for p in PAGINAS:
    os.makedirs(p['slug'], exist_ok=True)
    open(os.path.join(p['slug'], 'index.html'), 'w').write(pagina(p))

urls = [SITE + '/'] + [f"{SITE}/{p['slug']}/" for p in PAGINAS]
open('sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  ''.join(f"  <url><loc>{u}</loc><lastmod>{HOJE}</lastmod></url>\n" for u in urls) + '</urlset>\n')
print('\n'.join(urls))
json.dump([{k: p[k] for k in ('slug','titulo','grupo')} for p in PAGINAS], open('scripts/paginas.json','w'), ensure_ascii=False, indent=1)
