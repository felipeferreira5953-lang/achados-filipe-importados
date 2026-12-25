#!/usr/bin/env python3
# Gera o blog Achados Filipe Importados (HTML estatico)
import os
from urllib.parse import quote

BLOG = "/home/hatch/workspace/goals/filipe-importados-store/blog"
STORE = "https://filipe-importados.vercel.app"
WHATS = "https://wa.me/5581998028998"
DATE = "12 de dezembro de 2026"
DATE_ISO = "2026-12-12"

CSS = """
:root{--azul:#0b5ed7;--azul-escuro:#0a3d91;--azul-claro:#e8f1fd;--texto:#14213d;--cinza:#5b6b82;--borda:#dbe6f5;--verde:#1faa55}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--texto);background:#fff;line-height:1.65;-webkit-font-smoothing:antialiased}
.wrap{max-width:820px;margin:0 auto;padding:0 20px}
header{position:sticky;top:0;background:rgba(255,255,255,.95);border-bottom:1px solid var(--borda);backdrop-filter:blur(6px);z-index:10}
.header-in{display:flex;align-items:center;justify-content:space-between;padding:14px 0;gap:12px}
.logo{font-size:19px;font-weight:800;color:var(--azul-escuro);text-decoration:none;display:inline-flex;align-items:center;gap:9px}
.logo img{width:36px;height:36px;border-radius:50%;object-fit:cover;border:1px solid var(--borda);background:#fff}
.logo span{color:var(--azul)}
.btn{display:inline-block;background:var(--verde);color:#fff;text-decoration:none;font-weight:700;padding:12px 22px;border-radius:999px;font-size:16px;box-shadow:0 4px 14px rgba(31,170,85,.3)}
.btn-azul{background:var(--azul);box-shadow:0 4px 14px rgba(11,94,215,.3)}
.btn-pequeno{padding:9px 18px;font-size:15px}
.hero{background:linear-gradient(180deg,var(--azul-claro) 0%,#fff 100%);padding:48px 0 36px;text-align:center}
.hero h1{font-size:32px;line-height:1.2;color:var(--azul-escuro);max-width:680px;margin:0 auto 14px}
.hero p{font-size:17px;color:var(--cinza);max-width:600px;margin:0 auto}
.posts{padding:36px 0 56px;display:grid;gap:22px}
.post-card{border:1px solid var(--borda);border-radius:16px;overflow:hidden;background:#fff;display:flex;flex-direction:column}
.post-card img{width:100%;height:230px;object-fit:cover;display:block}
.post-card .corpo{padding:20px 22px 22px}
.post-card .data{font-size:13px;color:var(--cinza);margin-bottom:6px}
.post-card h2{font-size:21px;line-height:1.3;margin-bottom:8px}
.post-card h2 a{color:var(--azul-escuro);text-decoration:none}
.post-card p{color:#2c3e5d;margin-bottom:14px}
.ler-mais{font-weight:700;color:var(--azul);text-decoration:none}
article{padding:40px 0 20px}
article .data{font-size:14px;color:var(--cinza);margin-bottom:8px}
article h1{font-size:30px;line-height:1.25;color:var(--azul-escuro);margin-bottom:20px}
article img.capa{width:100%;height:auto;border-radius:16px;margin-bottom:26px;display:block}
article h2{font-size:22px;color:var(--azul-escuro);margin:30px 0 10px}
article p{margin-bottom:14px;color:#22314e;font-size:17px}
article ul{margin:0 0 16px 22px;color:#22314e;font-size:17px}
article li{margin-bottom:8px}
.cta{background:var(--azul-claro);border-radius:16px;padding:28px 24px;text-align:center;margin:36px 0}
.cta h2{margin:0 0 10px}
.cta p{margin-bottom:20px}
.cta .botoes{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.compartilhar{margin-top:18px}
.compartilhar a{color:var(--verde);font-weight:700;text-decoration:none}
.voltar{display:inline-block;margin:8px 0 0;color:var(--azul);font-weight:700;text-decoration:none}
footer{border-top:1px solid var(--borda);padding:26px 0;text-align:center;color:var(--cinza);font-size:14px}
footer a{color:var(--azul)}
.banner-achados{display:flex;align-items:center;gap:16px;background:linear-gradient(120deg,var(--azul) 0%,var(--azul-escuro) 100%);border-radius:16px;padding:18px 20px;color:#fff;text-decoration:none;margin-top:28px;box-shadow:0 6px 18px rgba(11,94,215,.25)}
.banner-achados img{width:56px;height:56px;border-radius:50%;background:#fff;object-fit:cover;flex:0 0 auto}
.banner-achados strong{display:block;font-size:19px;line-height:1.25}
.banner-achados span{font-size:14.5px;opacity:.92}
.banner-achados .seta{margin-left:auto;font-size:24px;font-weight:800}
.achados-hero{text-align:center;padding:36px 0 6px}
.achados-hero img.panda{width:104px;height:104px;border-radius:50%;object-fit:cover;border:2px solid var(--borda);background:#fff}
.achados-hero h1{font-size:30px;line-height:1.2;color:var(--azul-escuro);margin:14px 0 10px}
.achados-hero p{font-size:16.5px;color:var(--cinza);max-width:560px;margin:0 auto}
.aviso{background:#fff7e8;border:1px solid #f3d9a4;color:#6b4e12;border-radius:12px;padding:12px 16px;font-size:14px;margin:20px 0 4px}
.chips{display:flex;gap:8px;overflow-x:auto;padding:16px 2px 16px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.chips::-webkit-scrollbar{display:none}
.chip{flex:0 0 auto;border:1.5px solid var(--borda);background:#fff;color:var(--azul-escuro);font-weight:700;font-size:14px;padding:8px 16px;border-radius:999px;cursor:pointer;font-family:inherit}
.chip.ativo{background:var(--azul);border-color:var(--azul);color:#fff}
.grade{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
@media (min-width:640px){.grade{grid-template-columns:repeat(3,1fr)}}
.oferta{border:1px solid var(--borda);border-radius:14px;overflow:hidden;background:#fff;display:flex;flex-direction:column;position:relative}
.oferta .foto{width:100%;aspect-ratio:1/1;object-fit:cover;display:block;background:var(--azul-claro)}
.oferta .selo{position:absolute;top:8px;left:8px;background:#ee4d2d;color:#fff;font-weight:800;font-size:13px;padding:2px 8px;border-radius:6px;z-index:1}
.oferta .info{padding:10px 12px 12px;display:flex;flex-direction:column;gap:4px;flex:1}
.oferta .nome{font-size:14px;line-height:1.35;color:#22314e;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:38px}
.oferta .meta{font-size:12.5px;color:var(--cinza)}
.oferta .preco{font-size:19px;font-weight:800;color:var(--azul-escuro);margin-top:auto;padding-top:4px}
.oferta .preco small{display:block;font-size:11.5px;font-weight:600;color:var(--cinza)}
.btn-shopee{display:block;text-align:center;background:#ee4d2d;color:#fff;font-weight:700;text-decoration:none;padding:10px;border-radius:10px;font-size:15px;margin-top:6px}
.conferido{color:var(--cinza);font-size:13.5px;text-align:center;padding:16px 0 44px}
.ver-mais-wrap{text-align:center;padding:22px 0 4px}
.ver-mais{background:var(--azul);color:#fff;border:0;font-weight:800;font-size:16px;padding:14px 34px;border-radius:999px;cursor:pointer;font-family:inherit;box-shadow:0 6px 18px rgba(11,94,215,.25)}
.ver-mais:disabled{opacity:.65;cursor:default}
.fim-achados{color:var(--cinza);font-size:15px;font-weight:600}
.erro{background:#fdecec;border:1px solid #f5c2c2;color:#7a1f1f;border-radius:12px;padding:20px 18px;text-align:center;margin:6px 0 44px}
.erro button{margin-top:12px;background:var(--azul);color:#fff;border:0;font-weight:700;font-size:15px;padding:10px 22px;border-radius:999px;cursor:pointer;font-family:inherit}
.shimmer{border:1px solid var(--borda);border-radius:14px;overflow:hidden;background:#fff}
.shimmer .bloco{background:linear-gradient(100deg,var(--azul-claro) 40%,#f4f9ff 50%,var(--azul-claro) 60%);background-size:200% 100%;animation:brilho 1.2s infinite}
.shimmer .foto-fake{aspect-ratio:1/1}
.shimmer .linha{height:14px;margin:12px;border-radius:6px}
.shimmer .linha.curta{width:55%}
@keyframes brilho{from{background-position:180% 0}to{background-position:-20% 0}}
@media (max-width:600px){.hero h1{font-size:26px}article h1{font-size:25px}.post-card img{height:190px}.achados-hero h1{font-size:25px}}
"""

HEAD = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="https://achados-filipe-importados.vercel.app{og_image}">
<meta property="og:url" content="{page_url}">
<link rel="canonical" href="{page_url}">
<link rel="preconnect" href="https://www.googletagmanager.com">
<link rel="stylesheet" href="/style.css">
<link rel="manifest" href="/manifest.json">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<meta name="apple-mobile-web-app-title" content="Achados Filipe">
<meta name="theme-color" content="#0b5ed7">
<meta name="google-site-verification" content="laFb06G8_-N6-DROWVe5obwoszBXbU0psA1K43wgLec" />
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TJ1EJDV1GK"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-TJ1EJDV1GK');</script>
</head>
<body>
<header>
  <div class="wrap header-in">
    <a class="logo" href="/"><img src="/panda-208.jpg" alt="Panda, mascote da Filipe Importados" width="36" height="36" decoding="async">Achados <span>Filipe Importados</span></a>
    <a class="btn btn-pequeno" href="{store}" target="_blank" rel="noopener">Ir pra loja</a>
  </div>
</header>
"""

FOOT = """
<footer>
  <div class="wrap">
    Achados Filipe Importados — reviews honestas dos produtos da <a href="{store}" target="_blank" rel="noopener">Filipe Importados</a> · <a href="{whats}" target="_blank" rel="noopener">Falar no WhatsApp</a>.<br>
    Preços e disponibilidade podem mudar: confira o valor atual na página do produto.
  </div>
</footer>
<button id="topo" type="button" aria-label="Voltar ao topo" style="display:none;position:fixed;right:16px;bottom:16px;width:48px;height:48px;border:0;border-radius:50%;background:#0b5ed7;color:#fff;font-size:22px;font-weight:800;box-shadow:0 8px 22px rgba(11,94,215,.35);cursor:pointer;z-index:20">↑</button>
</body>
</html>
"""

POSTS = [
    {
        "slug": "redmi-watch-6-active",
        "img": "/img-redmi-watch-6-active.jpg",
        "date": "25 de dezembro de 2026",
        "date_iso": "2026-12-25",
        "title": "Smartwatch Xiaomi Redmi Watch 6 Active vale a pena? Tela AMOLED e bateria de até 18 dias",
        "desc": "Tela AMOLED de 1,85 polegada, chamadas por Bluetooth, mais de 140 modos esportivos e bateria de até 18 dias em uso leve. Veja pra quem o Redmi Watch 6 Active vale a pena e os pontos de atenção.",
        "excerpt": "O smartwatch da Xiaomi com tela AMOLED grande e brilhante, chamadas pelo pulso e bateria que dura dias — sem precisar carregar toda noite. Mas os 18 dias têm condição, e o IP68 também.",
        "product": f"{STORE}/produto/J1AKw4nyYbuEmRIVll1P",
        "cta_title": "Quer o seu Redmi Watch 6 Active?",
        "cta_text": "O smartwatch Xiaomi Redmi Watch 6 Active na cor preta está na Filipe Importados — confira o preço atual na página do produto. O frete e o prazo são confirmados no seu WhatsApp depois da compra.",
        "body": """
<p>Se você quer um smartwatch completo, mas não quer viver com o carregador na tomada, o <strong>Xiaomi Redmi Watch 6 Active</strong> é um dos nomes que mais aparecem na pesquisa. Na Filipe Importados ele está na cor preta, importado do Paraguai. O destaque dele é o conjunto: tela AMOLED grande, chamadas pelo pulso e bateria de vários dias. Mas tem dois detalhes que você precisa entender antes de comprar — o que significam os "até 18 dias" de bateria e o que o IP68 permite de verdade.</p>
<h2>O que é o Redmi Watch 6 Active</h2>
<p>É o smartwatch da linha Redmi, da Xiaomi, com sistema Xiaomi HyperOS e conexão Bluetooth 5.3. Ele funciona com celular Android 8.0 ou mais novo e iPhone com iOS 14.0 ou mais novo. Na caixa vêm o relógio, o cabo de carregamento magnético e o manual. Na prática:</p>
<ul>
<li><strong>Tela AMOLED quadrada de 1,85 polegada</strong>, com resolução de 390 × 450 pixels e brilho de até 1.200 nits — é o tipo de tela com preto de verdade e leitura boa mesmo com luz forte. Ela também pode ficar sempre ligada (Always-On Display), como o mostrador de um relógio comum.</li>
<li><strong>Chamadas por Bluetooth:</strong> com o celular por perto, dá pra atender e falar pelo próprio relógio, que tem alto-falante.</li>
<li><strong>Mais de 140 modos esportivos</strong> e monitoramento de saúde e sono, pra acompanhar treino, passos e descanso no dia a dia.</li>
<li><strong>Bateria de 470mAh:</strong> até 18 dias em uso leve, até 12 dias em uso normal e até 6 dias em uso intenso, segundo os testes da Xiaomi.</li>
<li><strong>Leve e fino:</strong> são 26 gramas sem a pulseira e 9,9mm de espessura, então ele não pesa no pulso nem enrosca na manga.</li>
<li><strong>Resistência IP68</strong> contra poeira e água, dentro das condições do teste.</li>
</ul>
<h2>Pra quem vale a pena</h2>
<p>Pra quem quer tela bonita e grande, notificação e chamada no pulso, acompanhamento de treino e sono — e, principalmente, pra quem não quer carregar o relógio toda noite. Se você já usa celular Xiaomi, a integração é natural; se usa outro Android ou iPhone compatível, ele também funciona. É um relógio pensado pro dia a dia inteiro: trabalho, treino e rua, sem aquela preocupação de bateria acabando no meio do dia.</p>
<h2>Pontos de atenção</h2>
<ul>
<li><strong>Os 18 dias são em uso leve:</strong> é o número máximo do teste da Xiaomi, com brilho baixo e vários monitoramentos desligados. No uso normal, a própria Xiaomi fala em até 12 dias; com a tela sempre ligada e tudo monitorando, cai pra até 6 dias. Continua sendo muita bateria — mas não conte com 18 dias usando tudo no máximo.</li>
<li><strong>IP68 não é relógio de piscina:</strong> ele aguenta poeira, suor, chuva e respingos do dia a dia, mas a Xiaomi deixa claro que ele não é feito pra banho, sauna, água quente nem esporte aquático de velocidade. Pra nadar, procure um modelo com certificação própria pra natação.</li>
<li><strong>A caixa é de plástico</strong> com revestimento de aparência metálica. É leve e confortável, mas não espere o peso e a sensação de um relógio de metal ou de grife.</li>
<li><strong>Chamada pelo pulso precisa do celular por perto:</strong> a ligação é por Bluetooth, então o relógio não substitui o celular longe de você.</li>
<li><strong>Medições de saúde são orientativas:</strong> servem pra acompanhar sua rotina, não substituem exame nem avaliação médica.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer um smartwatch completo de verdade — tela AMOLED grande e brilhante, chamadas no pulso, esporte e sono monitorados — com bateria que dura dias, não horas. Não vale pra quem quer relógio pra nadar ou faz questão de caixa de metal. Sabendo o que os números significam, o Redmi Watch 6 Active entrega muito pelo que custa. Confira o preço atual na loja e, se ficar alguma dúvida, chama no WhatsApp.</p>
""",
    },
    {
        "slug": "lattafa-eclaire",
        "img": "/img-lattafa-eclaire.jpg",
        "date": "23 de dezembro de 2026",
        "date_iso": "2026-12-23",
        "title": "Perfume Lattafa Eclaire vale a pena? Como é o cheiro do árabe de caramelo e leite",
        "desc": "Caramelo, leite, açúcar, mel e baunilha: como cheira o Lattafa Eclaire Eau de Parfum 100ml, pra quem vale a pena e os pontos de atenção antes de comprar.",
        "excerpt": "O perfume árabe de caramelo e leite que virou febre, em frasco de 100ml: doce de confeitaria, cremoso e marcante. Veja como ele cheira e pra quem ele combina.",
        "product": f"{STORE}/produto/DdWu9GnCGXX8xgo80ajF",
        "cta_title": "Quer o seu Lattafa Eclaire?",
        "cta_text": "O Lattafa Eclaire Eau de Parfum de 100ml está na Filipe Importados — confira o preço atual na página do produto. O frete e o prazo são confirmados no seu WhatsApp depois da compra.",
        "body": """
<p>Se você gosta de perfume doce, provavelmente já ouviu falar do <strong>Lattafa Eclaire</strong>. Lançado em 2024, ele virou um dos perfumes árabes femininos mais comentados do Brasil, com cheiro de confeitaria: caramelo, leite, açúcar, mel e baunilha. Mas vale a pena comprar o frasco de 100ml? Vamos ao que importa: como ele cheira de verdade e pra quem ele funciona.</p>
<h2>O que é o Lattafa Eclaire</h2>
<p>O Eclaire é um Eau de Parfum feminino de 100ml da Lattafa, marca de perfumaria dos Emirados Árabes Unidos. O nome vem do éclair, o doce francês — e a proposta é exatamente essa: um perfume gourmand, daqueles que cheiram a sobremesa. Não confunda com as versões que vieram depois, como Eclaire Pistache e Eclaire Banoffi, que são perfumes diferentes. O que está na loja é o Eclaire clássico.</p>
<h2>Como ele cheira</h2>
<ul>
<li><strong>Abertura:</strong> caramelo, leite e açúcar — doce e cremoso logo na primeira borrifada, com aquele cheiro de leite caramelizado.</li>
<li><strong>Coração:</strong> mel e flores brancas — o mel dá corpo ao doce, e as flores brancas entram discretas pra não deixar tudo só açúcar.</li>
<li><strong>Fundo:</strong> baunilha, praliné e almíscar — quente e macio, é o que fica na pele e na roupa depois.</li>
</ul>
<p>Na prática, o Eclaire é um perfume bem doce e cremoso, de presença marcante. Por ser Eau de Parfum, a concentração é alta: poucas borrifadas já resolvem, e exagerar pode ficar enjoativo pra você e pra quem está perto.</p>
<h2>Pra quem vale a pena</h2>
<p>Pra quem ama perfume doce, baunilhado e com cheiro de sobremesa — principalmente pra noite, encontro e dias mais frios, quando esse tipo de fragrância combina mais. Se você já gosta de perfumes árabes doces como o Yara ou o Khamrah, o Eclaire segue a mesma família, só que com o caramelo e o leite no centro.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>Ele é <strong>muito doce</strong>: se você prefere perfume fresco, cítrico ou bem leve pro dia a dia, o Eclaire provavelmente não é o seu estilo.</li>
<li>Em <strong>dia muito quente</strong> ou ambiente fechado, maneire nas borrifadas — caramelo e leite em excesso podem cansar.</li>
<li>Confira a <strong>versão</strong> antes de comprar em qualquer lugar: Eclaire Pistache e Eclaire Banoffi cheiram diferente. Este é o clássico, de caramelo e leite.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer um perfume árabe doce e marcante, em frasco grande de 100ml, sem pagar preço de grife europeia. O Eclaire fez fama porque entrega exatamente o que promete: cheiro de caramelo, leite e baunilha, com presença de verdade. Não vale pra quem procura perfume leve e fresco pro calor do dia a dia. Se o perfil combina com você, confira o preço atual na loja e, se ficar alguma dúvida, chama no WhatsApp.</p>
""",
    },
    {
        "slug": "jbl-go-5",
        "img": "/img-jbl-go-5.jpg",
        "date": "21 de dezembro de 2026",
        "date_iso": "2026-12-21",
        "title": "Caixa de som JBL Go 5 vale a pena? Bateria, IP68 e o que ela não faz",
        "desc": "Bluetooth 6.0, proteção IP68, até 10 horas de bateria com Playtime Boost e iluminação na borda. Veja pra quem a JBL Go 5 vale a pena e os pontos de atenção.",
        "excerpt": "A caixinha da JBL que cabe na palma da mão, aguenta água, poeira e queda, e toca até 10 horas. Mas é caixa pequena — veja o que esperar dela sem ilusão.",
        "product": f"{STORE}/produto/53zF6YsnXE3Xev0IlS0f",
        "cta_title": "Quer a sua JBL Go 5?",
        "cta_text": "A caixa de som JBL Go 5 Bluetooth na cor rosa está na Filipe Importados — confira o preço atual na página do produto. O frete e o prazo são confirmados no seu WhatsApp depois da compra.",
        "body": """
<p>A <strong>JBL Go 5</strong> é aquela caixinha de som que cabe na palma da mão e vai pra qualquer lugar: quarto, piscina, praia, mochila. Na Filipe Importados ela está na cor rosa, importada do Paraguai. Mas caixa pequena tem limite — e é isso que você precisa saber antes de comprar: o que ela entrega de verdade e onde ela não faz milagre.</p>
<h2>O que é a JBL Go 5</h2>
<p>É a caixa de som Bluetooth ultraportátil da JBL, com 230 gramas e alto-falante de 45mm com potência de 4,8W RMS. Na prática:</p>
<ul>
<li><strong>Bluetooth 6.0</strong> pra conectar no celular, tablet ou notebook, e aplicativo JBL Portable pra ajustar o som.</li>
<li><strong>Proteção IP68</strong> contra água e poeira, com corpo resistente a quedas — feita pra usar perto da piscina, na praia e sem medo de chuva.</li>
<li><strong>Bateria de até 8 horas</strong> de música, que chega a <strong>até 10 horas com o Playtime Boost</strong> ligado. A recarga é por USB-C e leva cerca de 3 horas.</li>
<li><strong>Iluminação ambiente na borda</strong>, com temas de luz que também avisam ligação, pareamento e bateria fraca.</li>
<li><strong>AirTouch e Auracast:</strong> encostando duas Go 5, elas viram um par estéreo (esquerda e direita); com Auracast, dá pra ligar várias caixas JBL compatíveis tocando juntas.</li>
<li><strong>Áudio por USB-C</strong> sem perda de qualidade, quando o aplicativo e o conteúdo que você ouve são compatíveis com esse formato.</li>
</ul>
<h2>Pra quem vale a pena</h2>
<p>Pra quem quer som portátil de verdade: ouvir música no quarto, no banho, na área da piscina, no churrasco pequeno ou levar na viagem sem ocupar espaço. Também é um presente certeiro na cor rosa — pequena, bonita e de marca conhecida. Se um dia quiser som estéreo, é só juntar uma segunda Go 5 pelo AirTouch.</p>
<h2>Pontos de atenção</h2>
<ul>
<li><strong>Ela é pequena, e o som acompanha o tamanho:</strong> são 4,8W RMS. Pra ambiente pequeno e uso pessoal, resolve muito bem; pra animar festa grande ou encher um quintal, procure uma caixa maior da linha JBL.</li>
<li><strong>As 10 horas são o teto, não a regra:</strong> são até 8 horas de música, mais 2 com o Playtime Boost. Volume alto e iluminação ligada comem bateria mais rápido.</li>
<li><strong>O cabo USB-C não acompanha a caixa:</strong> vem a Go 5, o guia rápido e o cartão de garantia. Você usa o cabo USB-C que já tem em casa pra carregar.</li>
<li><strong>Sem entrada auxiliar (P2):</strong> a conexão é por Bluetooth ou pelo cabo USB-C. Se o seu aparelho só tem saída de fone, ela não serve pra você.</li>
<li><strong>Estéreo e Auracast pedem companhia:</strong> o AirTouch precisa de uma segunda Go 5, e o Auracast, de outras caixas JBL compatíveis.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer a caixinha portátil completa: som JBL, proteção IP68 pra água, poeira e queda, bateria pro dia inteiro e um tamanho que vai na mochila sem pesar. Não vale pra quem procura volume de festa — aí o caminho é uma caixa maior. Sabendo o que ela é, a Go 5 é das melhores da categoria. Confira o preço atual na loja e, se ficar alguma dúvida, chama no WhatsApp.</p>
""",
    },
    {
        "slug": "lattafa-khamrah",
        "img": "/img-lattafa-khamrah.jpg",
        "date": "18 de dezembro de 2026",
        "date_iso": "2026-12-18",
        "title": "Perfume Lattafa Khamrah vale a pena? Como é o cheiro do árabe de canela e tâmaras",
        "desc": "Canela, tâmaras, praliné e baunilha: como cheira o Lattafa Khamrah Eau de Parfum 100ml, pra quem vale a pena e os pontos de atenção antes de comprar.",
        "excerpt": "Um dos perfumes árabes mais famosos do Brasil, em frasco de 100ml: doce, quente e especiado, com canela e tâmaras. Veja como ele cheira e pra quem ele combina.",
        "product": f"{STORE}/produto/PpURos9JM9SYNmQkQRyU",
        "cta_title": "Quer o seu Lattafa Khamrah?",
        "cta_text": "O Lattafa Khamrah Eau de Parfum de 100ml está na Filipe Importados — confira o preço atual na página do produto. O frete e o prazo são confirmados no seu WhatsApp depois da compra.",
        "body": """
<p>Se você já pesquisou perfume árabe, com certeza esbarrou no <strong>Lattafa Khamrah</strong>. Ele é um dos nomes mais comentados da perfumaria árabe no Brasil: doce, quente e especiado, com cheiro de canela e tâmaras. Mas vale a pena comprar o frasco grande de 100ml? Vamos ao que importa: como ele cheira de verdade e pra quem ele funciona.</p>
<h2>O que é o Lattafa Khamrah</h2>
<p>O Khamrah é um Eau de Parfum unissex de 100ml da Lattafa, marca de perfumaria dos Emirados Árabes Unidos, lançado em 2022. É o clássico da linha — depois dele a Lattafa lançou o Khamrah Qahwa, que é outro perfume, com café na composição. O que está na loja é o clássico, sem café.</p>
<h2>Como ele cheira</h2>
<ul>
<li><strong>Abertura:</strong> canela, noz-moscada e bergamota — especiado quente logo na primeira borrifada, com um toque cítrico leve pra não ficar pesado de cara.</li>
<li><strong>Coração:</strong> tâmaras, praliné e tuberosa — é aqui que ele fica doce e cremoso, com aquele cheiro de sobremesa que fez o Khamrah ficar famoso.</li>
<li><strong>Fundo:</strong> baunilha, fava tonka, benjoim, mirra e madeiras — quente, resinoso e confortável, é o que fica na pele e na roupa depois.</li>
</ul>
<p>Na prática, o Khamrah é um perfume doce e quente, de presença marcante. Por ser Eau de Parfum, a concentração é alta: poucas borrifadas já resolvem, e exagerar pode incomodar quem está perto.</p>
<h2>Pra quem vale a pena</h2>
<p>Pra quem gosta de perfume doce, especiado e marcante, principalmente pra noite, encontro e dias mais frios. Como é unissex, funciona pra homens e mulheres que curtem esse perfil quente de canela e baunilha. Se você conheceu o Khamrah na miniatura do nosso kit de perfumes árabes e gostou, este é o frasco grande dele.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>Ele é <strong>doce, quente e intenso</strong>: se você prefere perfume fresco, cítrico ou bem leve pro dia a dia, o Khamrah pode não ser o seu estilo.</li>
<li>Em <strong>dia muito quente</strong> ou ambiente fechado, maneire nas borrifadas — perfume árabe tem presença, e esse em especial.</li>
<li>Confira a <strong>versão</strong> antes de comprar em qualquer lugar: o Khamrah Qahwa tem café e cheira diferente. Este é o clássico, de tâmaras e canela.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer um perfume árabe doce e marcante, em frasco grande de 100ml, sem pagar preço de grife europeia. O Khamrah fez fama porque entrega exatamente isso: cheiro quente de canela, tâmaras e baunilha, com presença de verdade. Não vale pra quem procura perfume leve e fresco pro calor do dia a dia. Se o perfil combina com você, confira o preço atual na loja e, se ficar alguma dúvida, chama no WhatsApp.</p>
""",
    },
    {
        "slug": "fire-tv-stick-4k-select",
        "img": "/img-fire-tv-stick-4k-select.jpg",
        "date": "16 de dezembro de 2026",
        "date_iso": "2026-12-16",
        "title": "Fire TV Stick 4K Select vale a pena? O que ele faz — e o que ele não faz",
        "desc": "Imagem 4K, Alexa no controle e os principais streamings numa TV com HDMI. Veja pra quem o Fire TV Stick 4K Select vale a pena e os pontos de atenção do sistema Vega OS.",
        "excerpt": "Ele transforma uma TV com HDMI em smart TV 4K, com Alexa no controle. Mas tem um detalhe importante sobre os aplicativos que você precisa saber antes de comprar.",
        "product": f"{STORE}/produto/wztquSgI9TymkaTGDF9v",
        "cta_title": "Quer o seu Fire TV Stick 4K Select?",
        "cta_text": "O Fire TV Stick 4K Select está na Filipe Importados — confira o preço atual na página do produto. O frete e o prazo são confirmados no seu WhatsApp depois da compra.",
        "body": """
<p>Sua TV é boa, mas o sistema dela é lento, travou no tempo ou nem é smart? É pra isso que serve o <strong>Fire TV Stick 4K Select</strong>: um aparelhinho do tamanho de um pendrive grande que entra na entrada HDMI da TV e coloca os principais aplicativos de streaming nela, com imagem em 4K e comando de voz pela Alexa. Mas ele tem um detalhe importante que muita gente só descobre depois de comprar — e é justamente isso que você vai ver aqui.</p>
<h2>O que é o Fire TV Stick 4K Select</h2>
<p>É o aparelho de streaming da Amazon com 8GB de armazenamento e Wi-Fi 5, que acompanha o controle remoto com Alexa: você aperta o botão do microfone e pede o filme ou a série falando, sem digitar. O controle também liga a TV e ajusta o volume em TVs compatíveis, então dá pra deixar o controle antigo guardado. Na loja, ele é anunciado com acesso a aplicativos como Prime Video, Netflix, Disney+ e YouTube — lembrando que as assinaturas desses serviços não vêm inclusas.</p>
<ul>
<li><strong>Imagem em 4K</strong>, com HDR10, HDR10+ e HLG pra deixar cor e contraste mais vivos em conteúdo compatível.</li>
<li><strong>Alexa no controle:</strong> buscar filme, abrir aplicativo e controlar a reprodução falando.</li>
<li><strong>8GB de armazenamento</strong> pra instalar os aplicativos de streaming.</li>
<li><strong>Wi-Fi 5</strong> (2,4 GHz e 5 GHz) pra conectar na internet da casa.</li>
</ul>
<h2>Pra quem vale a pena</h2>
<p>Pra quem tem uma TV com entrada HDMI — principalmente TV 4K com sistema lento ou antigo — e assiste aos streamings mais conhecidos. Ele resolve a parte de aplicativo sem você precisar trocar de TV, e o comando de voz ajuda muito quem não gosta de ficar digitando nome de filme com as setinhas do controle. Também é prático pra levar em viagem e usar na TV do hotel ou da casa de praia, desde que tenha HDMI e Wi-Fi.</p>
<h2>Pontos de atenção</h2>
<ul>
<li><strong>O sistema é o Vega OS, da própria Amazon — não é Android.</strong> Só dá pra instalar os aplicativos da loja da Amazon: não instala aplicativo de fora, nem por APK. Nem todo aplicativo que existe pra Android tem versão pra ele, então, se você depende de algum aplicativo específico ou menos conhecido, confirme se ele existe pra esse aparelho antes de comprar.</li>
<li><strong>Não tem Dolby Vision.</strong> O HDR dele é HDR10, HDR10+ e HLG. Se a sua TV e o seu plano de streaming são focados em Dolby Vision, esse modelo não aproveita esse formato.</li>
<li><strong>Os 8GB são apertados:</strong> parte do espaço já vem ocupada pelo sistema, então não é aparelho pra encher de aplicativo. Pra quem usa os streamings principais, resolve.</li>
<li><strong>Wi-Fi 5, sem entrada de cabo de rede.</strong> Pra assistir em 4K sem travar, a internet precisa ser boa e o sinal do roteador precisa chegar bem até a TV.</li>
<li><strong>4K de verdade depende do conjunto:</strong> a TV precisa ser 4K, o filme ou série precisa estar em 4K e o seu plano do streaming precisa incluir essa qualidade.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer dar vida nova a uma TV com HDMI e assiste aos streamings mais conhecidos: imagem 4K, Alexa no controle e instalação simples, sem trocar de TV. Não vale pra quem precisa instalar aplicativo de fora da loja da Amazon ou faz questão de Dolby Vision — nesse caso, procure outro modelo antes de gastar. Se o seu uso é o básico bem feito, confira o preço atual na loja e, se ficar alguma dúvida sobre aplicativo ou compatibilidade, chama no WhatsApp antes de fechar.</p>
""",
    },
    {
        "slug": "lattafa-yara",
        "img": "/img-lattafa-yara.jpg",
        "date": "14 de dezembro de 2026",
        "date_iso": "2026-12-14",
        "title": "Perfume Lattafa Yara vale a pena? Como é o cheiro do árabe mais famoso",
        "desc": "Orquídea, tangerina, frutas tropicais e baunilha cremosa: como cheira o Lattafa Yara Eau de Parfum 100ml, pra quem vale a pena e os pontos de atenção.",
        "excerpt": "O perfume árabe feminino mais comentado do Brasil, em frasco grande de 100ml: doce, cremoso e atalcado. Veja como ele cheira e pra quem ele combina.",
        "product": f"{STORE}/produto/320Zj0SrKfqfC1dbdKmw",
        "cta_title": "Quer o seu Lattafa Yara?",
        "cta_text": "O Lattafa Yara Eau de Parfum de 100ml está na Filipe Importados — confira o preço atual na página do produto. O frete e o prazo são confirmados no seu WhatsApp depois da compra.",
        "body": """
<p>Se você já pesquisou perfume árabe, com certeza esbarrou no <strong>Lattafa Yara</strong>. Ele é provavelmente o perfume árabe feminino mais famoso do Brasil hoje: doce, cremoso e com aquele cheiro de baunilha que agrada fácil. Mas vale a pena comprar o frasco grande de 100ml? Vamos ao que importa: como ele cheira de verdade.</p>
<h2>O que é o Lattafa Yara</h2>
<p>O Yara é um Eau de Parfum feminino de 100ml da Lattafa, marca de perfumaria dos Emirados Árabes Unidos, lançado em 2020. É a versão clássica da linha, a do frasco rosa — a Lattafa depois lançou outras versões com o mesmo nome (como Yara Moi, Yara Tous e Yara Candy), cada uma com cheiro diferente. O que está na loja é o clássico.</p>
<h2>Como ele cheira</h2>
<ul>
<li><strong>Abertura:</strong> orquídea, heliotrópio e tangerina — um floral suave e levemente atalcado, com um toque cítrico leve no começo.</li>
<li><strong>Coração:</strong> acorde gourmand com frutas tropicais — é aqui que ele fica docinho e cremoso, o cheiro que fez o Yara ficar famoso.</li>
<li><strong>Fundo:</strong> baunilha, almíscar e sândalo — quente, macio e confortável, é o que fica na pele depois.</li>
</ul>
<p>Na prática, o Yara é um perfume doce e cremoso, sem ser pesado ou enjoativo pra maioria das pessoas. Por ser Eau de Parfum, a concentração é alta: poucas borrifadas já resolvem.</p>
<h2>Pra quem vale a pena</h2>
<p>Pra quem gosta de perfume doce, baunilhado e feminino, pra usar no dia a dia, no trabalho e em saídas. Também é uma aposta segura de presente, justamente por ser um cheiro que agrada muita gente. Se você conheceu o Yara na miniatura do nosso kit de perfumes árabes e gostou, este é o frasco grande dele.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>Ele é <strong>doce e atalcado</strong>: se você prefere perfume fresco, cítrico ou bem leve, o Yara pode não ser o seu estilo.</li>
<li>Em <strong>dia muito quente</strong> ou ambiente fechado, maneire nas borrifadas — perfume árabe tem presença.</li>
<li>Confira a <strong>versão</strong> antes de comprar em qualquer lugar: Yara Moi, Tous e Candy são perfumes diferentes. Este é o clássico, do frasco rosa.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer um perfume árabe doce e marcante, em frasco grande de 100ml, sem pagar preço de grife europeia. O Yara fez fama porque entrega exatamente isso: cheiro agradável, presença e custo-benefício. Confira o preço atual na loja e, se ficar alguma dúvida, chama no WhatsApp.</p>
""",
    },
    {
        "slug": "kit-perfumes-arabes",
        "img": "/img-kit-arabe.jpg",
        "title": "Kit 4 Perfumes Árabes 25ml (Yara, Asad, Khamrah e 9PM): vale a pena?",
        "desc": "Quatro dos perfumes árabes mais famosos em miniatura de 25ml num kit só. O que vem, como cada um cheira e pra quem vale a pena.",
        "excerpt": "Yara, Asad, Khamrah e 9PM num kit só, em miniaturas de 25ml. É o jeito mais barato de conhecer os árabes mais famosos sem pagar o frasco grande de cada um.",
        "product": f"{STORE}/produto/yPVP4URO8Ono2kioPHNl",
        "cta_title": "Quer o kit?",
        "cta_text": "O kit com os 4 perfumes árabes de 25ml está na Filipe Importados por R$ 249,99. O frete é combinado no WhatsApp depois da compra, com o prazo confirmado pra você.",
        "body": """
<p>Perfume árabe virou febre no Brasil — e não é à toa: são fragrâncias marcantes, com fixação forte e preço bem abaixo das grifes europeias. O problema é escolher um só no escuro. É aí que entra este kit: quatro dos nomes mais famosos da perfumaria árabe, em miniaturas de 25ml, pra você conhecer todos sem pagar o frasco grande de cada um.</p>
<h2>O que vem no kit</h2>
<ul>
<li><strong>Yara</strong> — o queridinho doce: baunilha, frutas e um fundo cremoso. É o perfume árabe feminino mais comentado do momento.</li>
<li><strong>Asad</strong> — amadeirado e especiado, com presença forte. Perfume masculino marcante, daqueles que anunciam que você chegou.</li>
<li><strong>Khamrah</strong> — doce e quente, com canela e baunilha. Cheiro de sobremesa chique, perfeito pra noite e dias frios.</li>
<li><strong>9PM</strong> — noturno e sedutor, com maçã e baunilha. Feito pra sair à noite.</li>
</ul>
<h2>Pra quem vale a pena</h2>
<p>Pra quem está entrando no mundo dos perfumes árabes e quer testar os famosos antes de investir num frasco de 100ml. Também funciona muito bem como presente: são quatro perfumes diferentes, um pra cada ocasião — dia, noite, frio e festa. E o tamanho de 25ml é ideal pra levar na bolsa, na mochila ou em viagem.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>São <strong>miniaturas de 25ml</strong>, não os frascos grandes de 100ml. É justamente por isso que o kit cabe no bolso.</li>
<li>Perfume árabe é intenso: duas ou três borrifadas costumam bastar. Exagerar pode incomodar quem está perto.</li>
<li>O frete deste kit é <strong>combinado no WhatsApp</strong> depois da compra, junto com a confirmação do prazo de entrega.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale — principalmente pra quem quer conhecer a perfumaria árabe sem gastar o preço de quatro frascos grandes. Você testa os quatro, descobre seu favorito e, se quiser, depois compra o frasco grande só dele. Por R$ 249,99 o kit inteiro, cada perfume sai por pouco mais de R$ 60.</p>
""",
    },
    {
        "slug": "smartwatch-w26",
        "img": "/img-w26.jpg",
        "title": "Smartwatch W26 vale a pena? O que ele faz de verdade",
        "desc": "Chamadas pelo relógio, notificações, batimentos, sono e modos esporte. Veja o que o smartwatch W26 entrega — e o que esperar dele sem ilusão.",
        "excerpt": "Visual de relógio premium, faz e atende chamadas, mostra notificações e acompanha sua saúde. Veja o que o W26 faz de verdade — e onde ele não faz milagre.",
        "product": f"{STORE}/produto/DzqC13cyFeLYbgFPuOgL",
        "cta_title": "Quer o seu W26?",
        "cta_text": "O smartwatch W26 está na Filipe Importados, com pagamento por Pix ou cartão. Confira o preço atual e o frete pelo seu CEP na página do produto.",
        "body": """
<p>O W26 é um dos smartwatches baratos mais vendidos no Brasil — e o motivo é simples: ele entrega o visual e as funções que a maioria das pessoas realmente usa, por uma fração do preço de um relógio de grife. Mas vale a pena pra você? Vamos ao que ele faz de verdade.</p>
<h2>O que ele faz</h2>
<ul>
<li><strong>Chamadas pelo relógio:</strong> faz e atende ligações por Bluetooth, falando direto no pulso, sem tirar o celular do bolso.</li>
<li><strong>Notificações:</strong> WhatsApp, Instagram, Facebook, SMS e outros aplicativos aparecem na tela.</li>
<li><strong>Saúde e esporte:</strong> batimentos cardíacos, monitor de sono, contagem de passos, calorias e modos de atividade física.</li>
<li><strong>Tela HD colorida</strong> com várias watchfaces pra trocar o visual do relógio.</li>
<li><strong>Extras úteis:</strong> controle de música, câmera remota do celular, despertador, cronômetro, calculadora e função de encontrar o celular.</li>
<li><strong>Compatível com Android e iPhone</strong>, com carregador magnético.</li>
</ul>
<h2>Pontos de atenção</h2>
<ul>
<li><strong>Bateria:</strong> dura em torno de 1 a 2 dias de uso, dependendo das funções ligadas. É relógio pra carregar com frequência, igual aos de grife.</li>
<li><strong>Água:</strong> aguenta respingos, chuva e lavar as mãos, mas não é pra mergulhar nem tomar banho quente com ele.</li>
<li><strong>Medições de saúde</strong> são orientativas, pra acompanhar o dia a dia — não substituem exame nem avaliação médica.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer um smartwatch completo pro dia a dia — chamada no pulso, notificação, esporte e sono — sem pagar preço de grife. Se você espera bateria de uma semana ou precisão médica, nenhum relógio dessa faixa entrega isso. Sabendo o que ele é, o W26 é um dos melhores custos-benefícios da categoria.</p>
""",
    },
    {
        "slug": "lattafa-raw-human",
        "img": "/img-lattafa.jpg",
        "title": "Lattafa Raw Human: o perfume árabe unissex que foge do óbvio",
        "desc": "Damasco, ameixa e pimenta rosa na abertura; couro e olíbano no fundo. Conheça o Raw Human, Eau de Parfum unissex de 100ml da Lattafa.",
        "excerpt": "Lançamento de 2024 da Lattafa: abertura frutada e picante, fundo quente de couro e resina. Um perfume árabe diferente dos doces de sempre.",
        "product": f"{STORE}/produto/FvlEMmby19x1vzVEVzDv",
        "cta_title": "Quer o Raw Human original?",
        "cta_text": "No momento o Lattafa Raw Human está temporariamente esgotado na Filipe Importados. Toque no botão abaixo pra pedir aviso no WhatsApp quando ele voltar. Enquanto isso, os kits de perfumes da loja estão vendendo normalmente — dá uma olhada no Kit 4 Perfumes Árabes.",
        "cta_btn_label": "Avise-me quando voltar",
        "cta_btn_href": "https://wa.me/5581998028998?text=Oi!%20Me%20avisa%20quando%20o%20Lattafa%20Raw%20Human%20voltar%20pra%20loja%3F",
        "cta_whats_label": "Ver os kits de perfumes",
        "cta_whats_href": f"{STORE}/produto/yPVP4URO8Ono2kioPHNl",
        "body": """
<p style="background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:12px 14px;color:#1e3a8a"><strong>⚠️ Temporariamente esgotado na loja.</strong> O Raw Human acabou no fornecedor por enquanto, sem prazo certo pra voltar. Peça pra ser avisado no WhatsApp no final deste texto — ou conheça os <a href="https://filipeimportados.vercel.app/produto/yPVP4URO8Ono2kioPHNl" target="_blank" rel="noopener">kits de perfumes</a> que estão vendendo na loja.</p>
<p>Nem todo perfume árabe é doce e baunilhado. O <strong>Raw Human</strong>, lançamento de 2024 da Lattafa, vai por outro caminho: é um Eau de Parfum unissex de 100ml com abertura frutada e picante e um fundo quente, de couro e resina. É perfume pra quem quer cheiro marcante e diferente do que todo mundo usa.</p>
<h2>Como ele cheira</h2>
<ul>
<li><strong>Abertura:</strong> damasco, ameixa e pimenta rosa — frutado suculento com um toque picante que chama atenção logo de cara.</li>
<li><strong>Coração:</strong> osmanthus, uma flor de cheiro suave e levemente frutado, que equilibra a intensidade da abertura.</li>
<li><strong>Fundo:</strong> couro, styrax e olíbano — quente, resinoso e com presença. É o que fica na pele e na roupa por horas.</li>
</ul>
<p>Na prática: começa frutado e vibrante e vai ficando mais quente e sensual com o tempo. Por ser Eau de Parfum, a fixação é forte — poucas borrifadas resolvem.</p>
<h2>Pra quem é</h2>
<p>Pra homens e mulheres que gostam de perfume com personalidade, principalmente pra noite, encontro e ocasiões em que você quer ser notado pelo cheiro. Se você já conhece os árabes doces (tipo Khamrah) e quer algo menos óbvio, o Raw Human é um passo natural.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>É um perfume <strong>intenso</strong>: em dia muito quente ou ambiente fechado, maneire nas borrifadas.</li>
<li>Na Filipe Importados ele é <strong>original, lacrado e importado</strong> — nada de réplica.</li>
<li>O frete e o prazo são <strong>confirmados no seu WhatsApp</strong> depois da compra.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer sair do óbvio sem pagar preço de grife europeia. O Raw Human entrega frasco de 100ml, concentração alta e um cheiro que não é igual ao de todo mundo — e na Filipe Importados ele costuma sair por menos que nos grandes marketplaces. No momento ele está esgotado na loja — peça o aviso no WhatsApp pra saber quando voltar.</p>
""",
    },
    {
        "slug": "kit-miniaturas-25ml",
        "img": "/img-kit-miniaturas.jpg",
        "title": "Kit 4 Miniaturas 25ml: Sauvage, Invictus, Bleu e 212 VIP sem pagar grife",
        "desc": "Quatro clássicos masculinos em miniatura de 25ml, em versões inspiradas. Pra variar o perfume da semana gastando pouco — com honestidade sobre o que é.",
        "excerpt": "Quatro dos perfumes masculinos mais famosos em miniaturas de 25ml. São inspirações, não os originais — e é exatamente por isso que cabem no bolso.",
        "product": f"{STORE}/produto/ZvrVJxu4lJN4EgAPqzLx",
        "cta_title": "Quer o kit de miniaturas?",
        "cta_text": "O kit com as 4 miniaturas de 25ml está na Filipe Importados por R$ 189,99. O frete é combinado no WhatsApp depois da compra, com o prazo confirmado pra você.",
        "body": """
<p>Sauvage, Invictus, Bleu de Chanel e 212 VIP estão entre os perfumes masculinos mais vendidos do mundo — e também entre os mais caros. Este kit junta os quatro em miniaturas de 25ml, em <strong>versões inspiradas</strong> nesses clássicos, por uma fração do preço de um frasco de grife só.</p>
<h2>O que vem no kit</h2>
<ul>
<li><strong>Sauvage</strong> — fresco e especiado, o cheiro masculino moderno mais copiado do mundo.</li>
<li><strong>Invictus</strong> — aquático e energizante, perfume de vitória, ótimo pro dia a dia.</li>
<li><strong>Bleu</strong> — elegante e versátil, funciona do trabalho ao jantar.</li>
<li><strong>212 VIP</strong> — noturno e festivo, feito pra sair.</li>
</ul>
<h2>Pra quem vale a pena</h2>
<p>Pra quem quer variar o perfume conforme o dia sem montar uma coleção cara: um pro trabalho, um pro dia a dia, um pra noite. O tamanho de 25ml também é perfeito pra mochila, academia e viagem — e o kit funciona muito bem como presente.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>São <strong>inspirações (contratipos)</strong>, não os perfumes originais das grifes. O cheiro segue a mesma proposta, mas fixação e projeção podem ser menores que as dos originais.</li>
<li>São miniaturas de <strong>25ml</strong> cada — tamanho de bolso, não frasco grande.</li>
<li>O frete é <strong>combinado no WhatsApp</strong> depois da compra, com o prazo confirmado pra você.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale pra quem quer cheiro de perfume famoso no dia a dia sem pagar preço de grife. Por R$ 189,99 você leva quatro fragrâncias diferentes — menos que a metade de um único frasco original. Sabendo que são inspirações, é um dos kits com melhor custo-benefício da loja.</p>
""",
    },
    {
        "slug": "kit-corpo-4-pecas",
        "img": "/img-kit-corpo.jpg",
        "title": "Kit Corpo 4 Peças: 2 body splash + 2 hidratantes pra rotina completa",
        "desc": "Dois body splash de 250ml e dois hidratantes de 200ml num kit só. Como usar, pra quem vale a pena e quanto sai cada peça.",
        "excerpt": "Hidratante pós-banho + body splash pra perfumar: o kit monta a rotina de cuidados completa, e cada peça sai por menos de R$ 60.",
        "product": f"{STORE}/produto/TgQaSK9XksI0c2vBSnae",
        "cta_title": "Quer o Kit Corpo?",
        "cta_text": "O Kit Corpo com 4 peças está na Filipe Importados por R$ 239,99. O frete é combinado no WhatsApp depois da compra, com o prazo confirmado pra você.",
        "body": """
<p>Body splash e hidratante são o tipo de produto que acaba rápido — e comprar um por um sai caro. Este kit resolve os dois de uma vez: <strong>2 body splash de 250ml + 2 hidratantes corporais de 200ml</strong>, pra montar a rotina de cuidados completa sem ficar sem estoque em casa.</p>
<h2>Como usar</h2>
<ul>
<li><strong>Hidratante (200ml):</strong> logo depois do banho, com a pele ainda úmida — é quando ele absorve melhor e segura a hidratação por mais tempo.</li>
<li><strong>Body splash (250ml):</strong> por cima, pra perfumar. Splash é mais leve que perfume: dá pra reaplicar durante o dia sem ficar enjoativo.</li>
<li>Usando os dois juntos, o cheiro dura mais: a pele hidratada segura a fragrância por mais tempo.</li>
</ul>
<h2>Pra quem vale a pena</h2>
<p>Pra quem gosta de sair do banho cheirosa todo dia e não quer ficar comprando de um em um. Com dois de cada, dá pra deixar um no banheiro e outro na bolsa ou no trabalho. Também é um presente certeiro: kit de autocuidado agrada praticamente todo mundo.</p>
<h2>Pontos de atenção</h2>
<ul>
<li>Body splash tem <strong>fixação mais leve que perfume</strong> — a proposta é cheiro fresco e reaplicável, não projeção forte.</li>
<li>O frete é <strong>combinado no WhatsApp</strong> depois da compra, com o prazo confirmado pra você.</li>
</ul>
<h2>Vale a pena?</h2>
<p>Vale. Por R$ 239,99 são quatro peças grandes — cada uma sai por menos de R$ 60, abaixo do que splash e hidratante costumam custar separados em perfumaria. É o kit pra quem quer rotina completa e estoque garantido por um bom tempo.</p>
""",
    },
]

JS_TOPO = """<script>
// JavaScript leve, sem biblioteca: botão voltar ao topo (só aparece depois de rolar).
(function () {
  var b = document.getElementById('topo');
  addEventListener('scroll', function () { b.style.display = scrollY > 600 ? 'block' : 'none'; }, { passive: true });
  b.addEventListener('click', function () { scrollTo({ top: 0, behavior: 'smooth' }); });
})();
</script>
"""

def page(title, desc, og_title, og_type, og_image, content, slug=""):
    page_url = "https://achados-filipe-importados.vercel.app/" + (slug + ".html" if slug else "")
    return (HEAD.format(title=title, desc=desc, og_title=og_title,
                        og_type=og_type, og_image=og_image, store=STORE, page_url=page_url)
            + content
            + FOOT.format(store=STORE, whats=WHATS).replace('</body>', JS_TOPO + '</body>'))

# index
cards = ""
for p in POSTS:
    cards += f"""
      <article class="post-card">
        <a href="/{p['slug']}.html"><img src="{p['img']}" alt="{p['title']}" loading="lazy" decoding="async"></a>
        <div class="corpo">
          <p class="data">{p.get('date', DATE)}</p>
          <h2><a href="/{p['slug']}.html">{p['title']}</a></h2>
          <p>{p['excerpt']}</p>
          <a class="ler-mais" href="/{p['slug']}.html">Ler a review →</a>
        </div>
      </article>"""

index_content = f"""
<div class="hero">
  <div class="wrap">
    <h1>Achados e reviews honestas</h1>
    <p>Testamos e contamos a verdade sobre os produtos da Filipe Importados: o que vale a pena, pra quem é e onde você precisa prestar atenção antes de comprar.</p>
  </div>
</div>
<div class="wrap">
  <a class="banner-achados" href="/achados-shopee.html">
    <img src="/panda-208.jpg" alt="Panda, mascote da Filipe Importados" width="56" height="56" loading="lazy" decoding="async">
    <span><strong>Achados Shopee</strong><span>Ofertas do dia garimpadas pra você, com preço conferido</span></span>
    <span class="seta">→</span>
  </a>
  <div class="posts">{cards}
  </div>
</div>
"""

with open(f"{BLOG}/index.html", "w", encoding="utf-8") as f:
    f.write(page(
        "Achados Filipe Importados — reviews honestas de produtos importados",
        "Reviews honestas de perfumes árabes, smartwatch e achados importados: o que vale a pena, pra quem é e os pontos de atenção antes de comprar.",
        "Achados Filipe Importados — reviews honestas",
        "website", "/img-kit-arabe.jpg", index_content))

# achados shopee (afiliado) — pagina dinamica que busca /api/achados da loja
ACHADOS_CONTENT = """
<div class="wrap">
  <div class="achados-hero">
    <img class="panda" src="/panda-208.jpg" alt="Panda, mascote da Filipe Importados" width="104" height="104" decoding="async">
    <h1>Achados Shopee</h1>
    <p>O panda garimpou as ofertas do momento na Shopee pra você: fone, smartwatch, perfume, tênis e utilidades pra casa, sempre com o preço conferido.</p>
  </div>
  <p class="aviso"><strong>Transparência:</strong> Links de afiliado: comprando por eles, você paga o mesmo preço e eu ganho uma comissão da Shopee. Preços conferidos na hora indicada e podem mudar.</p>
  <nav class="chips" aria-label="Categorias de achados">
    <button type="button" class="chip ativo" data-keyword="ofertas">Ofertas do dia</button>
    <button type="button" class="chip" data-keyword="fone bluetooth">Fones</button>
    <button type="button" class="chip" data-keyword="smartwatch">Smartwatch</button>
    <button type="button" class="chip" data-keyword="perfume">Perfumes</button>
    <button type="button" class="chip" data-keyword="tenis">Tênis</button>
    <button type="button" class="chip" data-keyword="utilidades casa">Casa</button>
  </nav>
  <div id="grade" class="grade" aria-live="polite"></div>
  <div class="ver-mais-wrap">
    <button type="button" id="ver-mais" class="ver-mais" hidden>Ver mais ofertas</button>
    <p id="fim-achados" class="fim-achados" hidden>Você viu todas as ofertas dessa categoria por agora 🐼</p>
  </div>
  <div id="erro" class="erro" hidden>
    <p>Ops, não consegui carregar os achados agora. Pode ser a conexão ou a Shopee fora do ar por um instante.</p>
    <button type="button" id="tentar">Tentar de novo</button>
  </div>
  <p id="conferido" class="conferido"></p>
</div>
<script>
(function () {
  var API = "https://filipeimportados.vercel.app/api/achados";
  var grade = document.getElementById("grade");
  var erro = document.getElementById("erro");
  var conferido = document.getElementById("conferido");
  var verMais = document.getElementById("ver-mais");
  var fimAchados = document.getElementById("fim-achados");
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip"));
  var LIMITE = 30;
  var atual = "ofertas";
  var pagina = 1;
  var vistos = {};
  var rodada = 0;
  var preBusca = null;
  var requisicaoAtual = null;
  var carregandoMais = false;

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }

  function preco(v) {
    var n = parseFloat(v);
    if (!isFinite(n)) return "";
    return n.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
  }

  function vendidos(v) {
    var n = Number(v);
    if (!isFinite(n) || n <= 0) return "";
    if (n >= 1000) {
      var mil = (n / 1000).toLocaleString("pt-BR", { maximumFractionDigits: 1 });
      return mil + " mil vendidos";
    }
    return n + " vendidos";
  }

  function carregando() {
    var html = "";
    for (var i = 0; i < 6; i++) {
      html += '<div class="shimmer" aria-hidden="true"><div class="bloco foto-fake"></div>' +
        '<div class="bloco linha"></div><div class="bloco linha curta"></div></div>';
    }
    grade.innerHTML = html;
    erro.hidden = true;
    verMais.hidden = true;
    fimAchados.hidden = true;
    conferido.textContent = "Carregando achados...";
  }

  function falhou() {
    grade.innerHTML = "";
    conferido.textContent = "";
    verMais.hidden = true;
    fimAchados.hidden = true;
    erro.hidden = false;
  }

  function atualizarBotao(temMais) {
    verMais.hidden = !temMais;
    verMais.disabled = false;
    verMais.textContent = "Ver mais ofertas";
    fimAchados.hidden = temMais;
  }

  function card(o) {
    var link = /^https:\\/\\//.test(o.offerLink || "") ? o.offerLink : "";
    if (!link) return "";
    var desconto = Number(o.discountRate);
    var selo = isFinite(desconto) && desconto > 0
      ? '<span class="selo">-' + Math.round(desconto) + '%</span>' : "";
    var foto = /^https:\\/\\//.test(o.imageUrl || "")
      ? '<img class="foto" src="' + esc(o.imageUrl) + '" alt="' + esc(o.name) + '" loading="lazy" onerror="this.style.visibility=\\'hidden\\'">'
      : '<div class="foto"></div>';
    var meta = [];
    var nota = parseFloat(o.ratingStar);
    if (isFinite(nota) && nota > 0) meta.push("★ " + nota.toLocaleString("pt-BR", { minimumFractionDigits: 1, maximumFractionDigits: 1 }));
    var vend = vendidos(o.sales);
    if (vend) meta.push(vend);
    var min = parseFloat(o.priceMin), max = parseFloat(o.priceMax);
    var faixa = isFinite(min) && isFinite(max) && max > min
      ? "<small>a partir de</small>" : "";
    return '<article class="oferta">' + selo + foto +
      '<div class="info">' +
      '<p class="nome">' + esc(o.name) + "</p>" +
      (meta.length ? '<p class="meta">' + esc(meta.join(" · ")) + "</p>" : "") +
      '<p class="preco">' + faixa + esc(preco(o.priceMin)) + "</p>" +
      '<a class="btn-shopee" href="' + esc(link) + '" target="_blank" rel="nofollow sponsored noopener">Ver na Shopee</a>' +
      "</div></article>";
  }

  function temMaisOfertas(dados) {
    if (dados && typeof dados.hasNextPage === "boolean") {
      return dados.hasNextPage;
    }
    return ((dados && dados.offers) || []).length >= LIMITE;
  }

  function esperar(ms) {
    return new Promise(function (resolve) { setTimeout(resolve, ms); });
  }

  // Cache da última resposta boa por categoria: se a Shopee/rede
  // falhar, mostra as ofertas guardadas com aviso honesto em vez
  // da tela de erro. Erro só aparece se nunca houve cache.
  var CACHE_PREFIXO = "achados-cache-v1:";
  function lerCache(keyword) {
    try {
      var bruto = window.localStorage.getItem(CACHE_PREFIXO + keyword);
      if (!bruto) return null;
      var dados = JSON.parse(bruto);
      var ofertas = (dados && dados.offers) || [];
      var validas = ofertas.filter(function (o) {
        return o && /^https:\/\//.test(o.offerLink || "");
      });
      return validas.length ? dados : null;
    } catch (e) { return null; }
  }
  function salvarCache(keyword, dados) {
    try {
      var copia = JSON.parse(JSON.stringify(dados));
      (copia.offers || []).forEach(function (o) {
        delete o.commissionRate;
        delete o.commission;
      });
      window.localStorage.setItem(CACHE_PREFIXO + keyword,
        JSON.stringify(copia));
    } catch (e) { /* sem espaço/sem permissão: segue sem cache */ }
  }
  function horaConferido(dados) {
    var quando = dados && dados.updatedAt ? new Date(dados.updatedAt) : null;
    return quando && !isNaN(quando)
      ? quando.toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" })
      : "";
  }

  // Busca uma página com repetição automática: a Shopee às vezes
  // demora, então tenta até 3 vezes, com espera crescente (2s, 5s)
  // e timeout generoso por tentativa (25s) sem travar a página.
  function buscarDados(keyword, pag, minhaRodada, controlador) {
    var esperas = [2000, 5000];
    var tentativa = 0;
    function tentar() {
      if (minhaRodada !== rodada) {
        return Promise.reject(new Error("categoria trocou"));
      }
      var ctrl = window.AbortController ? new AbortController() : null;
      var timer = null;
      var aoAbortarPai = null;
      if (ctrl) {
        timer = setTimeout(function () { ctrl.abort(); }, 25000);
        if (controlador.signal && controlador.signal.addEventListener) {
          aoAbortarPai = function () { ctrl.abort(); };
          controlador.signal.addEventListener("abort", aoAbortarPai);
        }
      }
      function limpar() {
        if (timer) clearTimeout(timer);
        if (aoAbortarPai && controlador.signal.removeEventListener) {
          controlador.signal.removeEventListener("abort", aoAbortarPai);
        }
      }
      return fetch(API + "?keyword=" + encodeURIComponent(keyword) +
            "&limit=" + LIMITE + "&page=" + pag,
            { signal: ctrl ? ctrl.signal : controlador.signal })
        .then(function (r) {
          limpar();
          if (!r.ok) throw new Error("HTTP " + r.status);
          return r.json();
        })
        .then(function (dados) {
          var ofertas = (dados && dados.offers) || [];
          var validas = ofertas.filter(function (o) {
            return o && /^https:\/\//.test(o.offerLink || "");
          });
          if (pag === 1 && !validas.length) throw new Error("sem ofertas");
          if (pag === 1) salvarCache(keyword, dados);
          return dados;
        })
        .catch(function (err) {
          limpar();
          if (minhaRodada !== rodada ||
              (controlador.signal && controlador.signal.aborted)) throw err;
          if (tentativa < esperas.length) {
            var espera = esperas[tentativa++];
            return esperar(espera).then(tentar);
          }
          throw err;
        });
    }
    return tentar();
  }

  function novaRequisicao(keyword, pag, minhaRodada) {
    var controlador = window.AbortController
      ? new AbortController()
      : { signal: undefined, abort: function () {} };
    var req = {
      keyword: keyword, pagina: pag, rodada: minhaRodada,
      controlador: controlador, dados: null,
      pronta: false, falhou: false, promessa: null
    };
    req.promessa = buscarDados(keyword, pag, minhaRodada, controlador)
      .then(function (dados) {
        req.dados = dados;
        req.pronta = true;
        return dados;
      }, function (err) {
        req.falhou = true;
        throw err;
      });
    // Evita erro não tratado se ninguém clicar em "Ver mais".
    req.promessa.catch(function () {});
    return req;
  }

  function renderizar(dados, pag, acrescentar, aviso) {
    var ofertas = (dados && dados.offers) || [];
    var novos = ofertas.filter(function (o) {
      if (!o || o.itemId == null || vistos[o.itemId]) return false;
      vistos[o.itemId] = true;
      return true;
    });
    var html = novos.map(card).join("");
    if (acrescentar) {
      grade.insertAdjacentHTML("beforeend", html);
    } else {
      grade.innerHTML = html;
    }
    pagina = pag;
    erro.hidden = true;
    var temMais = temMaisOfertas(dados);
    atualizarBotao(temMais);
    var hora = horaConferido(dados);
    conferido.textContent = aviso ||
      (hora ? "Preços conferidos às " + hora : "");
    return temMais;
  }

  // Assim que uma página aparece, já busca a próxima em segundo
  // plano: o clique em "Ver mais" só acrescenta os cards.
  function agendarPreBusca(temMais) {
    preBusca = null;
    if (!temMais) return;
    preBusca = novaRequisicao(atual, pagina + 1, rodada);
  }

  function cancelarRequisicoes() {
    if (preBusca) { preBusca.controlador.abort(); preBusca = null; }
    if (requisicaoAtual) {
      requisicaoAtual.controlador.abort();
      requisicaoAtual = null;
    }
    carregandoMais = false;
  }

  function buscar(keyword) {
    cancelarRequisicoes();
    atual = keyword;
    rodada++;
    pagina = 1;
    vistos = {};
    chips.forEach(function (c) {
      c.classList.toggle("ativo", c.getAttribute("data-keyword") === keyword);
    });
    var cache = lerCache(keyword);
    if (cache) {
      // Mostra já as ofertas guardadas e atualiza em segundo plano.
      var horaCache = horaConferido(cache);
      renderizar(cache, 1, false,
        "Atualizando ofertas..." +
        (horaCache ? " Preços conferidos às " + horaCache +
          ", podem ter mudado." : ""));
    } else {
      carregando();
    }
    var minhaRodada = rodada;
    var req = novaRequisicao(keyword, 1, minhaRodada);
    requisicaoAtual = req;
    req.promessa.then(function (dados) {
      if (minhaRodada !== rodada) return;
      requisicaoAtual = null;
      vistos = {};
      agendarPreBusca(renderizar(dados, 1, false));
    }).catch(function () {
      if (minhaRodada !== rodada) return;
      requisicaoAtual = null;
      if (cache) {
        var hora = horaConferido(cache);
        conferido.textContent =
          "Mostrando ofertas guardadas" +
          (hora ? " — preços conferidos às " + hora +
            ", podem ter mudado." : ".");
        erro.hidden = true;
      } else {
        falhou();
      }
    });
  }

  function concluirVerMais(dados, pag, minhaRodada) {
    if (minhaRodada !== rodada) return;
    carregandoMais = false;
    requisicaoAtual = null;
    agendarPreBusca(renderizar(dados, pag, true));
  }

  function buscarMais() {
    if (carregandoMais) return;
    var minhaRodada = rodada;
    var pag = pagina + 1;
    var req = null;
    if (preBusca && preBusca.keyword === atual &&
        preBusca.pagina === pag && preBusca.rodada === minhaRodada &&
        !preBusca.falhou) {
      req = preBusca;
      preBusca = null;
      if (req.pronta && req.dados) {
        // Pré-busca pronta: acrescenta na hora, sem esperar rede.
        concluirVerMais(req.dados, pag, minhaRodada);
        return;
      }
      // Pré-busca ainda em andamento: aproveita a mesma requisição.
    } else {
      if (preBusca) { preBusca.controlador.abort(); preBusca = null; }
      req = novaRequisicao(atual, pag, minhaRodada);
    }
    carregandoMais = true;
    requisicaoAtual = req;
    verMais.disabled = true;
    verMais.textContent = "Carregando...";
    req.promessa.then(function (dados) {
      concluirVerMais(dados, pag, minhaRodada);
    }).catch(function () {
      if (minhaRodada !== rodada) return;
      carregandoMais = false;
      requisicaoAtual = null;
      // Mantém os cards e devolve o botão pra tentar de novo.
      atualizarBotao(true);
    });
  }

  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      buscar(c.getAttribute("data-keyword"));
    });
  });
  verMais.addEventListener("click", buscarMais);
  document.getElementById("tentar").addEventListener("click", function () {
    buscar(atual);
  });

  buscar(atual);
})();
</script>
"""

with open(f"{BLOG}/achados-shopee.html", "w", encoding="utf-8") as f:
    f.write(page(
        "Achados Shopee — Filipe Importados",
        "Achados do dia na Shopee garimpados pelo panda da Filipe Importados: fones, smartwatch, perfumes, tênis e utilidades pra casa, com preço conferido.",
        "Achados Shopee — Filipe Importados",
        "website", "/icon-512.png", ACHADOS_CONTENT, slug="achados-shopee"))

# posts
for p in POSTS:
    share_text = quote(p['title'] + " — https://achados-filipe-importados.vercel.app/" + p['slug'] + ".html")
    content = f"""
<div class="wrap">
  <article>
    <p class="data">{p.get('date', DATE)} · Achados Filipe Importados</p>
    <h1>{p['title']}</h1>
    <img class="capa" src="{p['img']}" alt="{p['title']}" fetchpriority="high" decoding="async">
    {p['body']}
    <div class="cta">
      <h2>{p['cta_title']}</h2>
      <p>{p['cta_text']}</p>
      <div class="botoes">
        <a class="btn btn-azul" href="{p.get('cta_btn_href', p['product'])}" target="_blank" rel="noopener">{p.get('cta_btn_label', 'Ver na loja')}</a>
        <a class="btn" href="{p.get('cta_whats_href', WHATS)}" target="_blank" rel="noopener">{p.get('cta_whats_label', 'Chamar no WhatsApp')}</a>
      </div>
      <p class="compartilhar"><a href="https://wa.me/?text={share_text}" target="_blank" rel="noopener">Compartilhar este texto no WhatsApp</a></p>
    </div>
    <a class="voltar" href="/">← Ver todas as reviews</a>
  </article>
</div>
"""
    with open(f"{BLOG}/{p['slug']}.html", "w", encoding="utf-8") as f:
        f.write(page(
            f"{p['title']} | Achados Filipe Importados",
            p['desc'], p['title'], "article", p['img'], content, slug=p['slug']))

with open(f"{BLOG}/style.css", "w", encoding="utf-8") as f:
    f.write(CSS.strip() + "\n")

with open(f"{BLOG}/manifest.json", "w", encoding="utf-8") as f:
    f.write('{"name": "Achados Filipe Importados", "short_name": "Achados Filipe", '
            '"start_url": "/", "display": "standalone", "background_color": "#ffffff", '
            '"theme_color": "#0b5ed7", "icons": [{"src": "/icon-192.png", "sizes": "192x192", '
            '"type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}')

urls = [("https://achados-filipe-importados.vercel.app/", POSTS[0].get("date_iso", DATE_ISO)),
        ("https://achados-filipe-importados.vercel.app/achados-shopee.html", "2026-12-13")] + [
    (f"https://achados-filipe-importados.vercel.app/{p['slug']}.html",
     p.get("date_iso", DATE_ISO)) for p in POSTS]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u, mod in urls:
    sitemap += f"  <url><loc>{u}</loc><lastmod>{mod}</lastmod></url>\n"
sitemap += "</urlset>\n"
with open(f"{BLOG}/sitemap.xml", "w", encoding="utf-8") as f:
    f.write(sitemap)
with open(f"{BLOG}/robots.txt", "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\nSitemap: https://achados-filipe-importados.vercel.app/sitemap.xml\n")

print("arquivos gerados:", sorted(os.listdir(BLOG)))
