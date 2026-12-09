from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "Relatorio_Final_ABNT_Monitor_Civico_Local.pdf"
EVIDENCIAS = ROOT / "docs" / "evidencias"

PAGE_W, PAGE_H = A4
LEFT = 3 * cm
RIGHT = 2 * cm
TOP = 3 * cm
BOTTOM = 2 * cm
CONTENT_W = PAGE_W - LEFT - RIGHT


class AcademicDocTemplate(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        super().__init__(filename, **kwargs)
        frame = Frame(LEFT, BOTTOM, CONTENT_W, PAGE_H - TOP - BOTTOM, id="normal")
        self.addPageTemplates([PageTemplate(id="academic", frames=[frame], onPage=draw_page)])

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style_name = flowable.style.name
            if style_name in {"Heading1Academic", "Heading2Academic"}:
                level = 0 if style_name == "Heading1Academic" else 1
                self.notify("TOCEntry", (level, flowable.getPlainText(), self.page))


def draw_page(canvas, doc):
    canvas.saveState()
    if doc.page > 3:
        canvas.setStrokeColor(colors.HexColor("#B8B8B8"))
        canvas.setLineWidth(0.4)
        canvas.line(LEFT, PAGE_H - 1.45 * cm, PAGE_W - RIGHT, PAGE_H - 1.45 * cm)
        canvas.setFont("Times-Roman", 9)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(LEFT, PAGE_H - 1.15 * cm, "Monitor Cívico Local")
        canvas.drawRightString(PAGE_W - RIGHT, 1.1 * cm, str(doc.page))
    canvas.restoreState()


styles = getSampleStyleSheet()
styles.add(
    ParagraphStyle(
        name="BodyAcademic",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=12,
        leading=18,
        alignment=TA_JUSTIFY,
        firstLineIndent=1.25 * cm,
        spaceAfter=8,
    )
)
styles.add(
    ParagraphStyle(
        name="BodyNoIndent",
        parent=styles["BodyAcademic"],
        firstLineIndent=0,
    )
)
styles.add(
    ParagraphStyle(
        name="Heading1Academic",
        parent=styles["Heading1"],
        fontName="Times-Bold",
        fontSize=14,
        leading=18,
        spaceBefore=16,
        spaceAfter=10,
        alignment=TA_LEFT,
        keepWithNext=True,
    )
)
styles.add(
    ParagraphStyle(
        name="Heading2Academic",
        parent=styles["Heading2"],
        fontName="Times-Bold",
        fontSize=12,
        leading=16,
        spaceBefore=12,
        spaceAfter=7,
        alignment=TA_LEFT,
        keepWithNext=True,
    )
)
styles.add(
    ParagraphStyle(
        name="TitleAcademic",
        parent=styles["Title"],
        fontName="Times-Bold",
        fontSize=18,
        leading=24,
        alignment=TA_CENTER,
        spaceAfter=18,
    )
)
styles.add(
    ParagraphStyle(
        name="CoverAcademic",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=12,
        leading=18,
        alignment=TA_CENTER,
        spaceAfter=10,
    )
)
styles.add(
    ParagraphStyle(
        name="NatureAcademic",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=11,
        leading=16,
        alignment=TA_JUSTIFY,
        leftIndent=8 * cm,
        spaceBefore=4 * cm,
        spaceAfter=8,
    )
)
styles.add(
    ParagraphStyle(
        name="SmallAcademic",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=10,
        leading=13,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    )
)
styles.add(
    ParagraphStyle(
        name="CaptionAcademic",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=10,
        leading=13,
        alignment=TA_CENTER,
        spaceBefore=5,
        spaceAfter=3,
    )
)
styles.add(
    ParagraphStyle(
        name="CodeAcademic",
        parent=styles["Code"],
        fontName="Courier",
        fontSize=9,
        leading=12,
        leftIndent=0.5 * cm,
        rightIndent=0.5 * cm,
        spaceBefore=6,
        spaceAfter=10,
    )
)


def p(text, style="BodyAcademic"):
    return Paragraph(escape(text).replace("\n", "<br/>") , styles[style])


def heading(text, level=1):
    return Paragraph(escape(text), styles["Heading1Academic" if level == 1 else "Heading2Academic"])


def bullet(text):
    return Paragraph("- " + escape(text), styles["BodyNoIndent"])


def figure(path, caption):
    image = Image(str(path))
    max_w = CONTENT_W
    max_h = 17 * cm
    scale = min(max_w / image.imageWidth, max_h / image.imageHeight, 1)
    image.drawWidth = image.imageWidth * scale
    image.drawHeight = image.imageHeight * scale
    image.hAlign = "CENTER"
    return KeepTogether(
        [
            Spacer(1, 0.2 * cm),
            image,
            Paragraph(escape(caption), styles["CaptionAcademic"]),
            Paragraph("Fonte: elaboração dos autores (2026).", styles["CaptionAcademic"]),
        ]
    )


def build_story():
    story = []

    # Capa
    story.extend([Spacer(1, 2.2 * cm), p("FACULDADE UNIECAF", "CoverAcademic")])
    story.append(p("GRADUAÇÃO EM INTELIGÊNCIA ARTIFICIAL E AUTOMAÇÃO DIGITAL", "CoverAcademic"))
    story.extend([Spacer(1, 4.3 * cm), p("MARCOS DETRANO RODRIGUES JUNIOR", "CoverAcademic")])
    story.extend([Spacer(1, 3.2 * cm), Paragraph("MONITOR CÍVICO LOCAL", styles["TitleAcademic"])])
    story.append(p("ASSISTENTE CONVERSACIONAL PARA PARTICIPAÇÃO CIDADÃ", "CoverAcademic"))
    story.extend([Spacer(1, 4.5 * cm), p("SÃO PAULO - SP", "CoverAcademic"), p("2026", "CoverAcademic"), PageBreak()])

    # Folha de rosto
    story.extend([Spacer(1, 2.0 * cm), p("MARCOS DETRANO RODRIGUES JUNIOR", "CoverAcademic")])
    story.extend([Spacer(1, 2.8 * cm), Paragraph("MONITOR CÍVICO LOCAL", styles["TitleAcademic"])])
    story.append(p("ASSISTENTE CONVERSACIONAL PARA PARTICIPAÇÃO CIDADÃ", "CoverAcademic"))
    story.append(
        p(
            "Relatório acadêmico apresentado à Faculdade UniECAF como requisito de avaliação no curso de Graduação em Inteligência Artificial e Automação Digital.",
            "NatureAcademic",
        )
    )
    story.extend([Spacer(1, 4.0 * cm), p("SÃO PAULO - SP", "CoverAcademic"), p("2026", "CoverAcademic"), PageBreak()])

    # Sumário
    story.append(Paragraph("SUMÁRIO", styles["TitleAcademic"]))
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(name="TOC0", fontName="Times-Roman", fontSize=12, leading=18, leftIndent=0, firstLineIndent=0),
        ParagraphStyle(name="TOC1", fontName="Times-Roman", fontSize=11, leading=16, leftIndent=18, firstLineIndent=0),
    ]
    story.append(toc)
    story.append(PageBreak())

    story.extend(
        [
            heading("RESUMO", 1),
            p(
                "Este trabalho apresenta o Monitor Cívico Local, uma solução de automação cidadã desenvolvida com a plataforma n8n, o Telegram, o modelo de linguagem local Ollama/Llama e APIs públicas. O sistema permite que moradores registrem problemas urbanos por meio de uma conversa guiada, informando categoria, endereço e descrição. O fluxo classifica a urgência, gera resumo e próximo passo, geocodifica o endereço e consulta informações complementares de clima e qualidade do ar. Ao final, o cidadão recebe um protocolo e pode consultar chamados abertos. A proposta demonstra como low-code, dados públicos e inteligência artificial local podem ser combinados em uma aplicação com rastreabilidade, tolerância a falhas e foco em utilidade social."
            ),
            p("Palavras-chave: participação cidadã; n8n; Telegram; APIs públicas; inteligência artificial local; automação low-code.", "BodyNoIndent"),
            heading("ABSTRACT", 1),
            p(
                "This paper presents Monitor Cívico Local, a civic automation prototype that combines n8n, Telegram, a local Ollama/Llama model and public APIs. The system guides residents through the registration of neighborhood problems, classifies urgency, geocodes the reported address, retrieves weather and air-quality information, generates a tracking protocol and allows users to consult open requests. The project demonstrates how low-code orchestration, local artificial intelligence and public data can support accessible and traceable civic participation."
            ),
            p("Keywords: civic participation; n8n; Telegram; public APIs; local artificial intelligence; low-code automation.", "BodyNoIndent"),
        ]
    )

    story.extend(
        [
            heading("1 INTRODUÇÃO"),
            p("Informações públicas podem estar disponíveis na internet e, ainda assim, permanecer pouco acessíveis para a população. Serviços de mapas e dados ambientais são fontes relevantes, mas exigem consulta, interpretação e organização. Ao mesmo tempo, problemas urbanos cotidianos dependem de registros com localização e descrição suficientemente claras para permitir encaminhamento."),
            p("O Monitor Cívico Local foi desenvolvido para aproximar essas duas necessidades. De um lado, oferece ao morador uma conversa simples pelo Telegram. De outro, coordena APIs públicas, inteligência artificial local, persistência e mensagens por meio do n8n."),
            heading("2 PROBLEMA DE PESQUISA"),
            p("Como utilizar automação low-code, APIs públicas e inteligência artificial local para facilitar o registro de problemas do bairro e transformar dados públicos em informação compreensível para os moradores?"),
            heading("3 OBJETIVOS"),
            heading("3.1 Objetivo geral", 2),
            p("Desenvolver um protótipo de monitoramento cívico que receba relatos pelo Telegram, organize os dados e produza respostas contextualizadas por meio de um workflow n8n."),
            heading("3.2 Objetivos específicos", 2),
            *[bullet(item) for item in [
                "Criar uma interface conversacional com opções e etapas.",
                "Registrar categoria, endereço e descrição do problema.",
                "Classificar urgência em baixa, média, alta ou crise.",
                "Utilizar Ollama/Llama sem depender de uma API de IA paga.",
                "Geocodificar o endereço com Nominatim/OpenStreetMap.",
                "Consultar clima e qualidade do ar com Open-Meteo.",
                "Gerar protocolo rastreável.",
                "Listar chamados abertos.",
                "Tratar falhas externas sem descartar o chamado.",
                "Documentar a solução para reprodução e avaliação acadêmica.",
            ]],
            heading("4 JUSTIFICATIVA"),
            p("A escolha do Telegram reduz a barreira de acesso porque o usuário não precisa instalar uma aplicação específica. O n8n permite visualizar e auditar cada etapa do processo, tornando o protótipo adequado para demonstrar integração de APIs, automação e observabilidade. A utilização de Ollama local também cria uma alternativa didática para estudar IA sem enviar o conteúdo do relato a um provedor externo."),
            heading("5 FUNDAMENTAÇÃO TECNOLÓGICA"),
            heading("5.1 Automação low-code", 2),
            p("Plataformas low-code representam processos por nós conectados. No projeto, o n8n coordena gatilho, consulta HTTP, lógica condicional, código JavaScript, tratamento de falhas e envio de mensagens."),
            heading("5.2 APIs públicas", 2),
            p("APIs permitem que a aplicação consuma dados de outras fontes. O projeto utiliza Telegram, Nominatim e Open-Meteo. A arquitetura diferencia o dado principal do enriquecimento: se clima ou qualidade do ar falhar, o registro do chamado permanece válido."),
            heading("5.3 Inteligência artificial local", 2),
            p("O Ollama executa o modelo llama3.2:3b localmente. O prompt exige resposta JSON com categoria, urgência, sentimento, resumo e ação sugerida. O workflow valida a urgência e usa media como fallback quando a saída não atende ao contrato esperado."),
            heading("6 METODOLOGIA"),
            p("O desenvolvimento foi organizado em etapas: definição do problema; modelagem da conversa; construção do workflow n8n; integração do Ollama; integração de mapa, clima e qualidade do ar; criação do protocolo; testes de duplicidade, falha de API e persistência; documentação e preparação da demonstração."),
        ]
    )

    story.extend(
        [
            heading("7 DESENVOLVIMENTO DA SOLUÇÃO"),
            heading("7.1 Conversa guiada", 2),
            p("O morador inicia com /start. O workflow mantém a etapa por chat_id e apresenta opções para relatar, consultar chamados ou consultar previsão do tempo. No relato, o usuário informa categoria, endereço e descrição. Antes do processamento, os dados são exibidos para confirmação."),
            heading("7.2 Classificação e urgência", 2),
            p("O Ollama recebe o contexto do relato e retorna uma estrutura controlada. As categorias de urgência são baixa, média, alta e crise. O sistema não substitui os canais oficiais de emergência; a classificação serve para organização e priorização demonstrativa."),
            heading("7.3 Localização e dados ambientais", 2),
            p("O endereço informado passa pelo Nominatim. Quando há coordenadas, o workflow monta um link do OpenStreetMap e consulta Open-Meteo. Quando a localização não é encontrada, o endereço original é preservado e a mensagem utiliza um link de busca textual."),
            heading("7.4 Protocolo e chamados abertos", 2),
            p("Após o enriquecimento, o n8n gera um protocolo no formato MC-XXXXXXXX, armazena o registro no estado persistente do workflow e envia a resposta ao Telegram. O botão Chamados abertos recupera os registros com status aberto."),
            heading("8 ARQUITETURA"),
            Preformatted("Telegram -> n8n -> Ollama\n                 |-> Nominatim/OpenStreetMap\n                 |-> Open-Meteo\n                 |-> armazenamento persistente do n8n", styles["CodeAcademic"]),
            p("Para impedir duplicidade, o Telegram é consultado com long polling, offset persistido e histórico de update_id. Confirmações repetidas e geração repetida do mesmo protocolo são ignoradas em uma janela de proteção."),
            heading("9 RESULTADOS"),
            p("O protótipo permite abrir o menu do bot, conduzir o registro por botões, confirmar ou cancelar um relato, classificar urgência, consultar mapa, clima e qualidade do ar, gerar protocolo, listar chamados abertos e visualizar execuções no n8n."),
            p("As validações locais confirmaram que os nós JavaScript do workflow corrigido não apresentam erro de sintaxe. Também foi simulada a proteção contra confirmação duplicada: a primeira confirmação processa e a segunda não gera item adicional."),
            heading("10 LIMITAÇÕES"),
            p("O protótipo depende de conectividade com APIs públicas e do Ollama disponível no host. O armazenamento atual utiliza o estado persistente do n8n; uma implantação de produção deve migrar os chamados para PostgreSQL ou outro banco gerenciado, criar autenticação no painel e definir encaminhamento oficial para prefeitura ou subprefeitura."),
            p("O resultado da IA deve ser revisado em cenários reais. O sistema não deve ser usado como canal de emergência nem como decisão administrativa automática."),
            heading("11 CONCLUSÃO"),
            p("O Monitor Cívico Local demonstra uma aplicação prática de n8n como camada de orquestração. A solução conecta interação humana, IA local, APIs públicas, persistência, monitoramento e comunicação em um único processo. O principal resultado é reduzir a distância entre o cidadão e a informação, mantendo clareza sobre a origem dos dados e sobre as limitações do sistema."),
        ]
    )

    story.extend([PageBreak(), heading("12 APÊNDICE A - EVIDÊNCIAS DA DEMONSTRAÇÃO"), p("As figuras a seguir documentam a execução do protótipo no Telegram.", "BodyNoIndent")])
    figures = [
        ("01-menu-e-chamados-abertos.png", "Figura 1 - Menu principal e consulta de chamados"),
        ("02-preenchimento-e-confirmacao.png", "Figura 2 - Registro e confirmação do problema"),
        ("03-protocolo-enriquecido.png", "Figura 3 - Protocolo com dados complementares"),
        ("04-consulta-clima.png", "Figura 4 - Consulta de clima"),
    ]
    for filename, caption in figures:
        story.append(figure(EVIDENCIAS / filename, caption))
        story.append(PageBreak())

    story.extend(
        [
            heading("REFERÊNCIAS NORMATIVAS"),
            p("ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 14724:2024: informação e documentação - trabalhos acadêmicos - apresentação. Rio de Janeiro: ABNT, 2024.", "SmallAcademic"),
            p("ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 10520:2023: informação e documentação - citações em documentos - apresentação. Rio de Janeiro: ABNT, 2023.", "SmallAcademic"),
            p("ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 6023:2025: informação e documentação - referências - elaboração. Rio de Janeiro: ABNT, 2025.", "SmallAcademic"),
            heading("REFERÊNCIAS"),
            p("N8N. Documentação da plataforma n8n. Documentação oficial. Disponível em: https://docs.n8n.io/. Acesso em: 9 dez. 2026.", "SmallAcademic"),
            p("OLLAMA. Ollama: executar modelos de linguagem localmente. Documentação oficial. Disponível em: https://ollama.com/. Acesso em: 9 dez. 2026.", "SmallAcademic"),
            p("TELEGRAM. Telegram Bot API. Documentação oficial. Disponível em: https://core.telegram.org/bots/api. Acesso em: 9 dez. 2026.", "SmallAcademic"),
            p("OPEN-METEO. Weather and Air Quality APIs. Documentação oficial. Disponível em: https://open-meteo.com/. Acesso em: 9 dez. 2026.", "SmallAcademic"),
            p("OPENSTREETMAP. Nominatim Search API. Documentação oficial. Disponível em: https://nominatim.org/release-docs/latest/api/Search/. Acesso em: 9 dez. 2026.", "SmallAcademic"),
            heading("NOTA SOBRE A ENTREGA"),
            p("Este PDF foi gerado como versão final de conteúdo e evidências. Antes da entrega, confirme no manual da Faculdade UniECAF se são exigidos elementos adicionais, como folha de aprovação, dedicatória, agradecimentos ou ficha catalográfica. O sumário, a paginação e as figuras já foram organizados para a versão PDF.", "BodyNoIndent"),
        ]
    )
    return story


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = AcademicDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=LEFT,
        rightMargin=RIGHT,
        topMargin=TOP,
        bottomMargin=BOTTOM,
        title="Relatório Final ABNT - Monitor Cívico Local",
        author="Marcos Detrano Rodrigues Junior",
        subject="Relatório acadêmico do Monitor Cívico Local",
    )
    doc.multiBuild(build_story())
    print(OUTPUT)


if __name__ == "__main__":
    main()
