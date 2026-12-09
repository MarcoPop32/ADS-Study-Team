"""Conteúdo completo de FC 2: Software e Organização de Computadores (Mód. 7) + Redes e Internet (Mód. 8),
mais 12 exercícios exclusivos A–E, diagramas SVG e 2 rastreios passo a passo."""
from __future__ import annotations

MOD7_TOPICS = [
    {
        "id": "m7-1",
        "num": "7.1",
        "title": "Software: Classificação, Sistema Operacional (Time-Sharing) e GUI",
        "slideRef": "FC 2 / Aula 11 — Software e Organização de Computadores (Slides 1–13/37)",
        "summary": (
            "Para aproveitar todo o hardware precisamos de software, classificado em Básico (SO + Tradutores), "
            "Utilitários e Aplicativos (Desktop/Mobile). O SO gerencia CPU, memória, arquivos e E/S, podendo operar "
            "em time-sharing (GHz) e oferecer Interface Gráfica (GUI)."
        ),
        "bodyHtml": """
            <p>Um computador sem software é apenas metal e silício inertes. Conforme os slides da disciplina (Prof. Jorge Abílio / Márcio Moreira), o software divide-se em três grandes famílias apoiadas sobre o hardware:</p>
            <ul>
                <li><strong>Software Básico:</strong> conjunto de programas que define o <strong>padrão de comportamento</strong> do equipamento, tornando o hardware utilizável. Divide-se em <strong>Sistema Operacional (SO)</strong> e <strong>Tradutores</strong> (Interpretador, Compilador e Montador).</li>
                <li><strong>Utilitários:</strong> programas que complementam o SO e os aplicativos (ferramentas de disco, antivírus, compactadores, backup).</li>
                <li><strong>Aplicativos:</strong> programas voltados às necessidades mais próximas do usuário final, subdivididos nos slides em <strong>Desktop</strong> e <strong>Mobile</strong>.</li>
            </ul>
            <p><strong>Sistema Operacional (SO) — O Gerenciador de Recursos:</strong> provê um ambiente conveniente e eficiente entre o usuário e a máquina, controlando <strong>processos em execução</strong>, alocação/liberação de <strong>memória principal</strong>, <strong>discos/pastas/arquivos</strong> e dispositivos de <strong>E/S (I/O: input/output)</strong> como teclado, mouse, monitor, rede, modem e impressora.</p>
            <ul>
                <li><strong>Mono-usuário vs. Multi-usuário:</strong> no <em>mono-usuário</em> (Windows, Android, Linux em PC pessoal), apenas uma pessoa utiliza por vez. No <em>multi-usuário</em>, vários usuários/terminais compartilham a mesma CPU via <strong>Time-sharing</strong> (compartilhamento rápido de ciclos de CPU na casa dos <strong>GHz</strong>, alternando processos entre <em>Active state</em> e <em>Ready state</em>).</li>
                <li><strong>Monotarefa vs. Multitarefa:</strong> <em>monotarefa</em> executa apenas uma atividade por vez; <em>multitarefa</em> (padrão atual) executa várias tarefas concorrentemente.</li>
                <li><strong>GUI (Graphical User Interface):</strong> interface gráfica (Windows, macOS, iOS, Android, Linux KDE/X-Window) composta por <strong>ícones</strong>, <strong>mouse</strong> (posicionamento/apontamento), <strong>menus universais em cortina</strong> (barras de ferramentas/formatos) e <strong>janelas sobrepostas</strong>. Elimina a necessidade de decorar sintaxe de comandos em linha de texto (CLI).</li>
            </ul>""",
        "tableTitle": "Síntese — Arquitetura em Camadas e Classificações do SO (Slides 3–13)",
        "tableHeaders": ["Conceito / Eixo", "Definição Direta dos Slides", "Exemplos Citados"],
        "tableRows": [
            ["Arquitetura (baixo → cima)", "Hardware → Básicos → Utilitários → Aplicativos", "Cada camada abstrai e apoia a superior"],
            ["Software Básico", "Define comportamento do hardware; inclui SO e Tradutores", "Windows, Linux, Compiladores, Interpretadores"],
            ["SO Mono vs. Multi-usuário", "1 pessoa por vez vs. CPU compartilhada por Time-sharing (GHz)", "PC pessoal (Mono) vs. terminais/servidores (Multi)"],
            ["SO Mono vs. Multitarefa", "1 atividade por vez vs. múltiplas tarefas simultâneas", "Sistemas legados (Mono) vs. SOs modernos (Multi)"],
            ["GUI vs. CLI", "Ícones, mouse, menus cortina e janelas vs. comandos textuais", "Windows, macOS, iOS, Android, Linux KDE vs. Terminal"]
        ],
        "keyPoint": "Em prova: o Software Básico NÃO se resume ao Sistema Operacional — ele engloba também os TRADUTORES (Interpretador, Compilador e Montador)! E no multiusuário, o mecanismo que cria a ilusão de uso simultâneo é o Time-sharing alternando ciclos de CPU em GHz."
    },
    {
        "id": "m7-2",
        "num": "7.2",
        "title": "Linguagens de Programação (Alto/Baixo Nível) e Tradutores",
        "slideRef": "FC 2 / Aula 11 — Linguagens e Tradutores (Slides 14–22/37)",
        "summary": (
            "Linguagens combinam vocabulário + gramática com Sintaxe (forma) e Semântica (significado), variando da "
            "linguagem de máquina binária e Assembly até alto nível. Interpretadores, Compiladores e Montadores "
            "traduzem essas instruções para execução."
        ),
        "bodyHtml": """
            <p>Uma linguagem de programação é formada por <strong>vocabulário</strong> (conjunto de símbolos) e <strong>gramática</strong> (regras que especificam como programar), possuindo duas dimensões essenciais:</p>
            <ul>
                <li><strong>Sintaxe:</strong> a <em>forma de escrever</em> (ex.: <code>variavel = valor;</code>).</li>
                <li><strong>Semântica:</strong> o <em>significado</em> da instrução (ex.: atribuir aquele valor à variável em memória).</li>
            </ul>
            <p><strong>Espectro das Linguagens nos Slides:</strong></p>
            <ul>
                <li><strong>Linguagem de Máquina:</strong> código puramente binário (<code>0</code>s e <code>1</code>s) usado diretamente pelo processador — ex.: <code>0010 0001 1110</code> (colocar no registrador 1 o conteúdo da posição 14).</li>
                <li><strong>Baixo Nível (próxima da máquina):</strong> simplifica a linguagem de máquina usando abreviações/mnemônicos (ex.: <code>mov ax, [14];</code> em Assembly). Nos slides da aula, aparecem neste grupo: <em>Assembler/Assembly, C, C++, C# e Pascal</em> (pelo maior controle próximo ao hardware comparado a linguagens mais abstratas).</li>
                <li><strong>Alto Nível (próxima da linguagem humana):</strong> não exige conhecimento intrínseco do hardware; é mais fácil de ler, escrever e manter — ex.: <em>SQL, Java, PHP, JavaScript, Python, Kotlin, VB, .NET, Delphi, Cobol</em>.</li>
            </ul>
            <p><strong>Os 3 Tradutores (Subramo do Software Básico):</strong></p>
            <ul>
                <li><strong>Interpretador:</strong> lê <strong>1 instrução por vez</strong> do código-fonte, traduz para código de máquina e a executa na hora (ex.: Visual Basic, Python, PHP, JavaScript, algumas máquinas Java).</li>
                <li><strong>Compilador:</strong> lê <strong>todas as instruções</strong> do código-fonte (ex.: <code>.java</code>), traduz tudo e grava o programa compilado/objeto (ex.: <code>.class</code>).</li>
                <li><strong>Montador (no esquema dos slides):</strong> recebe o programa compilado/objeto, anexa funções de bibliotecas e gera o executável final (ex.: <code>.jar</code>). <em>(Nota técnica: em Ciência da Computação clássica, o tradutor de Assembly é o Assembler/Montador e o anexador de bibliotecas é o Ligador/Linker — em prova da disciplina, siga exatamente a tabela do Slide 19 abaixo!)</em></li>
            </ul>""",
        "tableTitle": "Resumo Oficial dos Tradutores — Tabela do Slide 19 (Aula 11)",
        "tableHeaders": ["Característica", "Interpretador", "Compilador", "Montador"],
        "tableRows": [
            ["Número de instruções", "1 (uma por vez)", "Todas (código completo)", "Todas"],
            ["Arquivo de entrada", "Fonte", "Fonte", "Objeto"],
            ["Arquivo de saída", "— (executa direto)", "Objeto", "Executável"],
            ["Erro de sintaxe", "Na hora (durante execução)", "Na saída (ao compilar)", "—"],
            ["Erro de execução", "Na hora", "Execução", "No executável"],
            ["Desempenho de execução", "Menor", "Melhor", "Melhor"],
            ["Dependência", "—", "Montador", "Compilador"]
        ],
        "keyPoint": "Decore a linha divisória do Slide 19: o Interpretador processa 1 instrução por vez, NÃO gera arquivo de saída e tem desempenho MENOR; Compilador e Montador processam TODAS as instruções, têm desempenho MELHOR e geram respectivamente Objeto (.class) e Executável (.jar)."
    },
    {
        "id": "m7-3",
        "num": "7.3",
        "title": "Utilitários (Disco, Antivírus, Compressão, Backup) e Aplicativos",
        "slideRef": "FC 2 / Aula 11 — Utilitários e Aplicativos (Slides 23–29/37)",
        "summary": (
            "Utilitários complementam o SO e os aplicativos (ferramentas de disco, antivírus, compressão, hibernação e "
            "backup completo/incremental). Aplicativos atendem às demandas diretas do usuário, sendo de Uso Geral "
            "ou Uso Específico."
        ),
        "bodyHtml": """
            <p><strong>Softwares Utilitários:</strong> complementam o Sistema Operacional e os aplicativos. Podem vir embutidos no SO ou serem instalados à parte, e podem ser produzidos pelo mesmo fabricante do SO ou por terceiros:</p>
            <ul>
                <li><strong>Ferramentas de disco:</strong> <em>Formatadores</em> (preparam discos para uso), <em>Desfragmentadores</em> (reorganizam arquivos no disco) e <em>Recuperadores</em> (marcam ou recuperam setores defeituosos).</li>
                <li><strong>Antivírus (e anti-spywares):</strong> protegem contra pragas digitais (ex.: Norton, McAfee, Trend Micro, Panda).</li>
                <li><strong>Compressão de dados:</strong> comprimem e restauram dados baseando-se em <strong>padrões de repetições</strong> (ex.: zip, arj, winzip, gzip).</li>
                <li><strong>Hibernação:</strong> salva a sessão atual do equipamento na memória não-volátil para voltar exatamente ao mesmo estado ao religar.</li>
                <li><strong>Backup (cópia de segurança):</strong> copia dados do HD para mídias de backup (ex.: Cheyenne, Seagate, Microsoft) em dois modos principais: <strong>Completo</strong> (copia todo o conteúdo / todos os arquivos) e <strong>Incremental</strong> (copia somente os arquivos que foram modificados).</li>
            </ul>
            <p><strong>Softwares Aplicativos:</strong> voltados às necessidades práticas do usuário (ambientes <strong>Desktop</strong> e <strong>Mobile</strong>), classificados quanto à abrangência:</p>
            <ul>
                <li><strong>Uso Geral:</strong> o mesmo programa serve a várias aplicações diferentes — ex.: ferramentas de produtividade (editores de texto, planilhas, apresentadores) e bancos de dados.</li>
                <li><strong>Uso Específico:</strong> construídos sob medida para uma única finalidade — ex.: folha de pagamento, controle de estoque, contas a pagar e a receber, contabilidade.</li>
            </ul>""",
        "tableTitle": "Comparativo — Utilitários, Backup e Aplicativos (Slides 23–29)",
        "tableHeaders": ["Categoria / Subtipo", "Objetivo Principal", "Exemplos dos Slides"],
        "tableRows": [
            ["Utilitário — Disco", "Formatar, desfragmentar e recuperar setores defeituosos", "Formatadores, Desfragmentadores, Recuperadores"],
            ["Utilitário — Segurança & Compressão", "Detectar malware e reduzir tamanho via padrões de repetição", "Antivírus (Norton/McAfee); zip, gzip, winzip, arj"],
            ["Backup Completo vs. Incremental", "Copiar tudo vs. copiar apenas o que foi modificado", "Ferramentas Cheyenne, Seagate, Microsoft"],
            ["Aplicativo de Uso Geral", "Mesmo software atende a múltiplos problemas distintos", "Editores de texto, planilhas, apresentadores, SGBDs"],
            ["Aplicativo de Uso Específico", "Resolve exclusivamente a finalidade para a qual foi criado", "Folha de pagamento, controle de estoque, contabilidade"]
        ],
        "keyPoint": "Pegadinha clássica de prova: Backup COMPLETO copia todos os arquivos sempre; Backup INCREMENTAL copia somente os arquivos modificados. Já um editor de texto ou planilha é Aplicativo de USO GERAL, enquanto um sistema de Folha de Pagamento é de USO ESPECÍFICO."
    },
    {
        "id": "m7-4",
        "num": "7.4",
        "title": "Organização de Computadores: von Neumann, RISC vs. CISC, IPS/FLOPS e Microcontrolador",
        "slideRef": "FC 2 / Aula 11 — Organização de Computadores (Slides 30–37/37)",
        "summary": (
            "A arquitetura de von Neumann conecta CPU (ULA + UC), RAM, ROM e controladores via 3 barramentos. CPUs "
            "variam entre RISC e CISC, têm desempenho medido em IPS/FLOPS e originam microprocessadores, "
            "microcomputadores e microcontroladores embarcados."
        ),
        "bodyHtml": """
            <p><strong>Arquitetura de von Neumann (Slide 31):</strong> organiza o computador interligando a <strong>CPU</strong> (composta pela <strong>ULA</strong> — Unidade de Lógica e Aritmética — e pela <strong>UC</strong> — Unidade de Controle), a <strong>Memória RAM</strong>, a <strong>Memória ROM</strong> e o <strong>Controlador de Periféricos</strong> (teclado, mouse, impressora, HD, áudio, modem etc.) por meio de três barramentos: <strong>Barramento de Controle</strong>, <strong>Barramento de Endereço</strong> e <strong>Barramento de Dados</strong>.</p>
            <p><strong>Instruções da CPU:</strong> cada operação executada tem um código binário único de identificação e pode receber <code>0</code>, <code>1</code> ou mais parâmetros (a soma recebe dois, por exemplo). Quem decodifica e comanda a execução da instrução é a <strong>Unidade de Controle (UC)</strong>.</p>
            <ul>
                <li><strong>RISC (Reduced Instruction Set Computer):</strong> conjunto de instruções reduzido ao mínimo e altamente otimizado; CPUs historicamente mais caras porém mais rápidas; gera <strong>programas mais extensos</strong> (ex.: <em>IBM PowerPC</em> e <em>ARM</em>).</li>
                <li><strong>CISC (Complex Instruction Set Computer):</strong> conjunto amplo de instruções (com redundância); CPUs mais baratas; gera <strong>programas menores</strong> (ex.: família <em>Intel, Pentium, AMD</em>).</li>
            </ul>
            <p><strong>Métricas de Desempenho e Escala de Chips:</strong></p>
            <ul>
                <li><strong>IPS (Instructions Per Second):</strong> quantas instruções a CPU executa por segundo (<em>kIPS, MIPS, GIPS</em>).</li>
                <li><strong>FLOPS (FLoating-point Operations Per Second):</strong> mais moderna e significativa; mede operações de ponto flutuante por segundo — <em>kiloFLOPS</em> (10³), <em>megaFLOPS</em> (10⁶), <em>gigaFLOPS</em> (10⁹), <em>teraFLOPS</em> (10¹²) e <em>petaFLOPS</em> (10¹⁵).</li>
                <li><strong>Microprocessador vs. Microcomputador vs. Microcontrolador:</strong> <em>Microprocessador</em> é uma CPU inteiramente em um único chip; <em>Microcomputador</em> é o computador cuja CPU é um microprocessador; <em>Microcontrolador</em> integra no mesmo chip um microprocessador + periféricos internos (conversores AD, portas seriais e paralelas) para <strong>hardware embarcado</strong> e coleta portátil de dados.</li>
            </ul>""",
        "tableTitle": "Referências Históricas de MIPS/FLOPS e Comparativo RISC vs. CISC (Slides 33–37)",
        "tableHeaders": ["Item / Equipamento", "Ano / Escala", "Característica ou Marca Registrada (Slides 33–36)"],
        "tableRows": [
            ["RISC (PowerPC, ARM)", "Conjunto Reduzido", "Instruções simples otimizadas; programas mais extensos"],
            ["CISC (Intel, Pentium, AMD)", "Conjunto Complexo", "Instruções amplas/redundantes; programas menores"],
            ["Intel 8080 → Core i7 EE", "1974 → 2011", "Evolução de 0,333 MIPS (1974) para 177.730 MIPS (2011)"],
            ["Calculadora comum → IBM Sequoia", "1976 → 2012", "Salto de 10 FLOPS (1976) para > 16 petaFLOPS (10¹⁵, 2012)"],
            ["Microprocessador vs. Microcontrolador", "Chip único vs. SoC", "Microcontrolador embute conversores AD + portas seriais/paralelas (embarcado)"]
        ],
        "keyPoint": "Não inverta RISC com CISC: RISC tem POUCAS instruções otimizadas e gera programas MAIORES (mais extensos); CISC tem MUITAS instruções complexas e gera programas MENORES. E quem embute conversores AD e portas seriais/paralelas no mesmo chip para sistemas embarcados é o MICROCONTROLADOR!"
    }
]

MOD8_TOPICS = [
    {
        "id": "m8-1",
        "num": "8.1",
        "title": "Comunicação de Dados e o Modelo OSI (7 Camadas — ISO 1977)",
        "slideRef": "FC 2 / Aula 12 — Redes de Computadores e Internet (Slides 1–5)",
        "summary": (
            "Toda comunicação exige Emissor, Receptor, Mensagem, Meio Físico e Protocolo. O Modelo OSI (ISO, 1977) "
            "padroniza a comunicação em 7 camadas — da Aplicação até a camada Física sobre o meio físico."
        ),
        "bodyHtml": """
            <p>Para que dois dispositivos troquem dados em rede, são necessários cinco <strong>Elementos da Comunicação</strong> (Slide 3): <strong>Emissor</strong> (quem envia), <strong>Receptor</strong> (quem recebe), <strong>Mensagem</strong> (dados transmitidos), <strong>Meio Físico</strong> (par trançado, cabo coaxial, fibra óptica, ondas de rádio) e <strong>Protocolo</strong> (o conjunto de regras que governa a conversa).</p>
            <p><strong>O Modelo OSI (Open System Interconnection — Sistema Aberto de Interconexão):</strong></p>
            <ul>
                <li>Desenvolvido em <strong>1977</strong> pela <strong>ISO</strong> (<em>International Organization for Standardization</em>).</li>
                <li>Ponto crítico destacado nos slides: <strong>o modelo teórico veio depois da realidade</strong>; na prática, o <strong>modelo TCP/IP é o padrão de fato</strong> da Internet!</li>
                <li>Organiza o tráfego de rede em <strong>7 camadas</strong> simétricas entre Emissor e Receptor (de cima para baixo: 7 → 1):</li>
            </ul>
            <ol start="7" reversed>
                <li><strong>Aplicação:</strong> aplicativo propriamente dito (ex.: browser, ERP, clientes de e-mail).</li>
                <li><strong>Apresentação:</strong> criptografia, compressão e tradução/codificação de caracteres.</li>
                <li><strong>Sessão:</strong> gerenciamento de conexão, autenticação e tipo de comunicação entre hosts.</li>
                <li><strong>Transporte:</strong> Qualidade de Serviço (QoS), sequenciamento e confiabilidade ponta a ponta.</li>
                <li><strong>Rede:</strong> roteamento entre redes distintas e endereçamento lógico (<strong>IP</strong>).</li>
                <li><strong>Enlace:</strong> controle de fluxo e detecção/correção de erros entre máquinas adjacentes.</li>
                <li><strong>Física:</strong> aspectos mecânicos e elétricos dos sinais (ex.: Ethernet física) transmitidos pelo <strong>Meio Físico</strong> (par trançado, cabo coaxial, fibra etc.).</li>
            </ol>""",
        "tableTitle": "As 7 Camadas do Modelo OSI (Slide 5 — Aula 12)",
        "tableHeaders": ["Nº", "Camada OSI", "Função / Responsabilidade (Slide 5)", "Exemplos / Palavras-chave"],
        "tableRows": [
            ["7", "Aplicação", "Aplicativo propriamente dito usado pelo usuário", "Browser, ERP, HTTP, SMTP"],
            ["6", "Apresentação", "Criptografia, compressão e tradução de caracteres", "TLS/SSL formato, compactação, ASCII/UTF-8"],
            ["5", "Sessão", "Controle de conexão, autenticação e tipo de diálogo", "Abertura/manutenção de sessões"],
            ["4", "Transporte", "Qualidade de Serviço (QoS) e sequenciamento", "Segmentação e controle ponta a ponta"],
            ["3", "Rede", "Roteamento e endereçamento lógico entre redes", "IP (Internet Protocol), roteadores"],
            ["2", "Enlace", "Controle de fluxo e correção de erros entre máquinas", "Quadros, endereço MAC, switches"],
            ["1", "Física", "Aspectos mecânicos e elétricos sobre o meio físico", "Ethernet física, par trançado, coaxial, fibra"]
        ],
        "keyPoint": "Pegadinha clássica dos slides: o Modelo OSI (1977, ISO) tem 7 camadas e surgiu DEPOIS da prática real — o padrão DE FATO da Internet é o TCP/IP! Memorize também onde fica cada função: Criptografia/Compressão = Apresentação (6); IP/Roteamento = Rede (3); Correção de erros entre máquinas = Enlace (2)."
    },
    {
        "id": "m8-2",
        "num": "8.2",
        "title": "O Modelo TCP/IP (Padrão de Fato) vs. Modelo OSI",
        "slideRef": "FC 2 / Aula 12 — Modelo TCP/IP (Slides 4 e 6)",
        "summary": (
            "Enquanto o OSI define 7 camadas teóricas, o TCP/IP é o padrão de fato da Internet, agrupando Aplicação, "
            "Transporte (TCP), Internet (IP), Acesso à Rede e camada Física em uma pilha mais enxuta."
        ),
        "bodyHtml": """
            <p>No Slide 6 da Aula 12, o <strong>Modelo TCP/IP</strong> aparece contrastado diretamente com a arquitetura OSI, demonstrando como as funções superiores e inferiores foram consolidadas na pilha real usada pelos sistemas operacionais e pela Internet:</p>
            <ul>
                <li><strong>Aplicação (TCP/IP):</strong> absorve as camadas OSI de <em>Aplicação, Apresentação e Sessão</em>, lidando com aplicativos como browser e ERP.</li>
                <li><strong>Transporte:</strong> comunicação <em>Host-a-host</em> e QoS de transporte (protocolo <strong>TCP</strong>).</li>
                <li><strong>Internet:</strong> inter-redes e endereçamento/roteamento entre redes (protocolo <strong>IP</strong> — equivale à camada de <em>Rede</em> do OSI).</li>
                <li><strong>Acesso à Rede:</strong> controle de fluxo e correção de erros entre máquinas na rede local (equivale ao <em>Enlace</em> do OSI).</li>
                <li><strong>Física:</strong> aspectos mecânicos e elétricos (Ethernet) acoplados ao meio físico (par trançado, cabo coaxial, fibra). <em>(Em parte da literatura de Tanenbaum, Acesso à Rede + Física são tratadas juntas como 4 camadas; nos slides da disciplina, o diagrama traz explicitamente essas 5 divisões.)</em></li>
            </ul>""",
        "tableTitle": "Correspondência Direta: Modelo OSI (7 Camadas) ↔ Modelo TCP/IP (Slide 6)",
        "tableHeaders": ["Modelo TCP/IP (Slide 6)", "Camadas OSI Equivalentes", "Papel Principal na Comunicação"],
        "tableRows": [
            ["Aplicação", "Aplicação + Apresentação + Sessão", "Software do usuário, formatação/criptografia e sessão"],
            ["Transporte (TCP)", "Transporte", "Entrega host-a-host, ordenação e QoS de transporte"],
            ["Internet (IP)", "Rede", "Endereçamento IP e roteamento entre múltiplas redes"],
            ["Acesso à Rede", "Enlace", "Controle de fluxo e correção de erros no enlace local"],
            ["Física (+ Meio Físico)", "Física", "Sinais elétricos/ópticos em par trançado, coaxial ou fibra"]
        ],
        "keyPoint": "Na comparação OSI vs. TCP/IP dos slides: a camada 'Internet' do TCP/IP corresponde à camada 'Rede' do OSI (IP), 'Acesso à Rede' corresponde ao 'Enlace', e a camada 'Aplicação' do TCP/IP reúne Aplicação, Apresentação e Sessão do OSI."
    },
    {
        "id": "m8-3",
        "num": "8.3",
        "title": "Topologias de Rede (Barramento, Estrela, Anel, Malha) e Tamanho (LAN, MAN, WAN)",
        "slideRef": "FC 2 / Aula 12 — Topologias e Classificação pelo Tamanho (Slides 7–11)",
        "summary": (
            "Redes organizam-se fisicamente/logicamente em Barramento, Estrela, Anel ou Malha, e classificam-se pelo "
            "alcance em LAN (até 180m ou 10km; 10M/100M/1Gbps), MAN (10–100 km) e WAN (> 100 km, como a Internet)."
        ),
        "bodyHtml": """
            <p><strong>Topologias Comuns (Slide 7):</strong></p>
            <ul>
                <li><strong>Barramento:</strong> todos os nós conectam-se a um único cabo backbone compartilhado com terminadores nas pontas (custo baixo, mas falha no cabo principal para toda a rede).</li>
                <li><strong>Estrela:</strong> todos os dispositivos ligam-se a um nó central concentrador (switch/hub/roteador). É a mais usada em LANs modernas; se um cabo de estação romper, as demais continuam operando.</li>
                <li><strong>Anel:</strong> cada estação conecta-se à vizinha formando um circuito fechado circular (dados percorrem o anel até o destino).</li>
                <li><strong>Malha (Mesh):</strong> múltiplos caminhos redundantes entre os nós, oferecendo alta tolerância a falhas e roteamento alternativo (muito comum em backbones WAN/Internet).</li>
            </ul>
            <p><strong>Classificação pelo Tamanho / Alcance Geográfico (Slides 8–11):</strong></p>
            <ul>
                <li><strong>LAN (Local Area Network — Rede Local):</strong> distâncias curtas de <strong>180 m sem repetidor</strong> ou até <strong>10 km usando repetidores</strong>; taxas clássicas citadas nos slides: <strong>10 Mbps (Ethernet)</strong>, <strong>100 Mbps (Fast-Ethernet)</strong> e <strong>1 Gbps (Gigabit)</strong>. Interliga clientes, servidores, notebooks, smartphones e tablets via switch/roteador Wi-Fi.</li>
                <li><strong>MAN (Metropolitan Area Network — Rede Metropolitana):</strong> alcance de <strong>10 a 100 km</strong> (exemplo dos slides: rede de <strong>TV a cabo</strong> na cidade).</li>
                <li><strong>WAN (Wide Area Network — Rede de Longa Distância):</strong> alcance <strong>acima de 100 km</strong>, cobrindo países e continentes (exemplo clássico: a <strong>Internet</strong>).</li>
            </ul>""",
        "tableTitle": "Guia Rápido — Topologias e Alcances LAN / MAN / WAN (Slides 7–11)",
        "tableHeaders": ["Tipo / Critério", "Alcance / Estrutura", "Taxas / Exemplos dos Slides"],
        "tableRows": [
            ["Topologia Barramento / Estrela", "Cabo único compartilhado vs. nó central (switch/hub)", "Estrela domina LANs; falha isolada não derruba a rede"],
            ["Topologia Anel / Malha", "Circuito fechado vs. múltiplas conexões redundantes", "Malha maximiza redundância em redes críticas/WANs"],
            ["LAN (Local Area Network)", "180 m (sem repetidor) até 10 km (com repetidores)", "10 Mbps (Ethernet), 100 Mbps (Fast), 1 Gbps (Gigabit)"],
            ["MAN (Metropolitan Area Network)", "De 10 a 100 km (escala urbana/metropolitana)", "Exemplo clássico: TV a cabo"],
            ["WAN (Wide Area Network)", "Acima de 100 km (longa distância / global)", "Exemplo máximo: Internet"]
        ],
        "keyPoint": "Guarde os números exatos dos slides da Aula 12: LAN = 180 m sem repetidor (até 10 km com repetidor), Ethernet 10 Mbps / Fast-Ethernet 100 Mbps / Gigabit 1 Gbps; MAN = 10 a 100 km (TV a cabo); WAN = acima de 100 km (Internet)."
    },
    {
        "id": "m8-4",
        "num": "8.4",
        "title": "Modos de Transmissão: Simplex, Half-Duplex e Full-Duplex",
        "slideRef": "FC 2 / Aula 12 — Modos de Transmissão (Slides 13–15)",
        "summary": (
            "Dependendo do sentido possível no canal de comunicação, a transmissão pode ser unidirecional (Simplex), "
            "bidirecional alternada um por vez (Half-duplex) ou bidirecional simultânea (Full-duplex)."
        ),
        "bodyHtml": """
            <p>Nos slides finais da Aula 12, os canais de comunicação são classificados em três <strong>Modos de Transmissão</strong> de acordo com a direção do fluxo entre Emissor e Receptor:</p>
            <ul>
                <li><strong>Simplex:</strong> comunicação em <strong>uma única direção</strong> permanente (quem transmite nunca recebe no mesmo canal, e quem recebe nunca transmite de volta). <em>Exemplos dos slides:</em> <strong>rádio</strong> e <strong>TV</strong> aberta.</li>
                <li><strong>Half-duplex:</strong> comunicação ocorre <strong>nas duas direções</strong>, porém <strong>um de cada vez</strong> (enquanto A envia, B apenas escuta; quando A termina, B pode responder). <em>Exemplo dos slides:</em> <strong>rádio amador</strong> (walkie-talkie / "câmbio").</li>
                <li><strong>Full-duplex:</strong> comunicação acontece <strong>nas duas direções ao mesmo tempo</strong> (transmissão e recepção simultâneas sem esperar o outro terminar). <em>Exemplo dos slides:</em> <strong>telefone</strong>.</li>
            </ul>""",
        "tableTitle": "Comparativo Direto — Modos de Transmissão de Dados (Slides 13–15)",
        "tableHeaders": ["Modo", "Direções Possíveis", "Simultaneidade", "Exemplo Clássico dos Slides"],
        "tableRows": [
            ["Simplex", "Apenas 1 direção (Emissor → Receptor)", "Unidirecional fixa", "Rádio e TV"],
            ["Half-duplex", "2 direções (Emissor ↔ Receptor)", "Um de cada vez (alternado)", "Rádio amador"],
            ["Full-duplex", "2 direções (Emissor ⇄ Receptor)", "Ao mesmo tempo (simultâneo)", "Telefone"]
        ],
        "keyPoint": "Para nunca errar em prova: Simplex = 1 mão só (Rádio/TV); Half-duplex = 2 mãos, MAS uma de cada vez (Rádio amador); Full-duplex = 2 mãos AO MESMO TEMPO (Telefone)."
    }
]

FC2_DIAGRAMS = {
    "m7-1": """
<div class="diagram-card">
  <div class="diagram-title">Arquitetura de Camadas do Software &amp; Subdivisão do Software Básico (Slides 3–4/37)</div>
  <svg viewBox="0 0 760 215" class="tech-svg" role="img" aria-label="Camadas de software e ramificação do Software Básico">
    <rect x="14" y="14" width="230" height="186" rx="10" class="svg-panel"/>
    <text x="129" y="34" text-anchor="middle" class="svg-h">Arquitetura em Camadas</text>
    <rect x="44" y="46" width="170" height="30" rx="6" class="svg-box-amber"/>
    <text x="129" y="65" text-anchor="middle" class="svg-b">Aplicativos (Desktop/Mobile)</text>
    <rect x="44" y="84" width="170" height="30" rx="6" class="svg-box-teal"/>
    <text x="129" y="103" text-anchor="middle" class="svg-b">Utilitários</text>
    <rect x="44" y="122" width="170" height="30" rx="6" class="svg-box-blue"/>
    <text x="129" y="141" text-anchor="middle" class="svg-b">Software Básico</text>
    <rect x="44" y="160" width="170" height="30" rx="6" class="svg-box-green"/>
    <text x="129" y="179" text-anchor="middle" class="svg-b">Hardware Físico</text>

    <rect x="266" y="14" width="480" height="186" rx="10" class="svg-panel"/>
    <text x="506" y="34" text-anchor="middle" class="svg-h">Ramificação Oficial do Software Básico (Slide 4)</text>
    <rect x="286" y="88" width="110" height="40" rx="8" class="svg-box-blue"/>
    <text x="341" y="112" text-anchor="middle" class="svg-b">SW Básico</text>
    <line x1="396" y1="100" x2="438" y2="70" class="svg-wire-hi"/>
    <line x1="396" y1="116" x2="438" y2="146" class="svg-wire-hi"/>

    <rect x="438" y="48" width="132" height="42" rx="7" class="svg-box-teal"/>
    <text x="504" y="67" text-anchor="middle" class="svg-b">Sistema Operacional</text>
    <text x="504" y="82" text-anchor="middle" class="svg-sm">Processos, RAM, I/O</text>

    <rect x="438" y="126" width="132" height="42" rx="7" class="svg-box-amber"/>
    <text x="504" y="146" text-anchor="middle" class="svg-b">Tradutores</text>
    <text x="504" y="160" text-anchor="middle" class="svg-sm">Transformam código</text>

    <line x1="570" y1="138" x2="606" y2="108" class="svg-wire"/>
    <line x1="570" y1="147" x2="606" y2="147" class="svg-wire"/>
    <line x1="570" y1="156" x2="606" y2="182" class="svg-wire"/>
    <rect x="606" y="92" width="122" height="28" rx="6" class="svg-pill"/>
    <text x="667" y="110" text-anchor="middle" class="svg-b">Interpretador</text>
    <rect x="606" y="133" width="122" height="28" rx="6" class="svg-pill"/>
    <text x="667" y="151" text-anchor="middle" class="svg-b">Compilador</text>
    <rect x="606" y="168" width="122" height="26" rx="6" class="svg-pill"/>
    <text x="667" y="185" text-anchor="middle" class="svg-b">Montador</text>
  </svg>
</div>""",
    "m7-2": """
<div class="diagram-card">
  <div class="diagram-title">Espectro de Linguagens (Alto → Baixo Nível → Máquina) &amp; Fluxo Compilador + Montador</div>
  <svg viewBox="0 0 760 190" class="tech-svg" role="img" aria-label="Espectro de linguagens e fluxo de compilação">
    <rect x="14" y="14" width="330" height="162" rx="10" class="svg-panel"/>
    <text x="179" y="34" text-anchor="middle" class="svg-h">Nível de Abstração (Slide 15)</text>
    <rect x="34" y="46" width="290" height="32" rx="6" class="svg-box-green"/>
    <text x="179" y="66" text-anchor="middle" class="svg-b">Alto Nível: SQL, Java, Python, PHP, JS, Kotlin</text>
    <rect x="34" y="88" width="290" height="32" rx="6" class="svg-box-amber"/>
    <text x="179" y="108" text-anchor="middle" class="svg-b">Baixo Nível: Pascal, C, C++, C#, Assembly</text>
    <rect x="34" y="130" width="290" height="32" rx="6" class="svg-box-alt"/>
    <text x="179" y="150" text-anchor="middle" class="svg-mono">Máquina (Binário): 0010 0001 1110</text>

    <rect x="364" y="14" width="382" height="162" rx="10" class="svg-panel"/>
    <text x="555" y="34" text-anchor="middle" class="svg-h">Pipeline Compilador → Montador (Slides 17–19)</text>
    <rect x="380" y="64" width="90" height="44" rx="6" class="svg-box-blue"/>
    <text x="425" y="84" text-anchor="middle" class="svg-b">Fonte</text>
    <text x="425" y="99" text-anchor="middle" class="svg-sm">.java</text>
    <line x1="470" y1="86" x2="494" y2="86" class="svg-wire-hi"/>
    <rect x="494" y="56" width="102" height="60" rx="6" class="svg-box-teal"/>
    <text x="545" y="79" text-anchor="middle" class="svg-b">Compilador</text>
    <text x="545" y="95" text-anchor="middle" class="svg-sm">Gera Objeto</text>
    <text x="545" y="108" text-anchor="middle" class="svg-sm">(.class)</text>
    <line x1="596" y1="86" x2="620" y2="86" class="svg-wire-hi"/>
    <rect x="620" y="56" width="110" height="60" rx="6" class="svg-box-amber"/>
    <text x="675" y="79" text-anchor="middle" class="svg-b">Montador</text>
    <text x="675" y="95" text-anchor="middle" class="svg-sm">+ Bibliotecas</text>
    <text x="675" y="108" text-anchor="middle" class="svg-sm">→ .jar (Exec.)</text>
    <text x="555" y="148" text-anchor="middle" class="svg-sm">Interpretador: lê e executa 1 instrução por vez (sem gerar saída)</text>
  </svg>
</div>""",
    "m7-4": """
<div class="diagram-card">
  <div class="diagram-title">Arquitetura de "von Neumann" (Slide 31 — CPU, Memórias, Controlador e 3 Barramentos)</div>
  <svg viewBox="0 0 760 220" class="tech-svg" role="img" aria-label="Arquitetura de von Neumann com CPU, RAM, ROM, Controladores e três barramentos">
    <rect x="12" y="12" width="736" height="196" rx="10" class="svg-panel"/>
    <rect x="190" y="24" width="530" height="18" rx="4" class="svg-box-green"/>
    <text x="455" y="37" text-anchor="middle" class="svg-b">Barramento de Controle</text>
    <rect x="190" y="48" width="530" height="18" rx="4" class="svg-box-blue"/>
    <text x="455" y="61" text-anchor="middle" class="svg-b">Barramento de Endereço</text>

    <rect x="28" y="28" width="142" height="148" rx="8" class="svg-box-alt"/>
    <text x="99" y="47" text-anchor="middle" class="svg-h">CPU</text>
    <rect x="40" y="58" width="118" height="46" rx="6" class="svg-box-amber"/>
    <text x="99" y="79" text-anchor="middle" class="svg-b">ULA</text>
    <text x="99" y="94" text-anchor="middle" class="svg-sm">Lógica e Aritmética</text>
    <rect x="40" y="116" width="118" height="46" rx="6" class="svg-box-teal"/>
    <text x="99" y="137" text-anchor="middle" class="svg-b">UC</text>
    <text x="99" y="152" text-anchor="middle" class="svg-sm">Unidade de Controle</text>

    <rect x="208" y="86" width="120" height="74" rx="8" class="svg-box-blue"/>
    <text x="268" y="118" text-anchor="middle" class="svg-b">Memória RAM</text>
    <text x="268" y="135" text-anchor="middle" class="svg-sm">Volátil • Leitura/Escrita</text>

    <rect x="352" y="86" width="120" height="74" rx="8" class="svg-box-amber"/>
    <text x="412" y="118" text-anchor="middle" class="svg-b">Memória ROM</text>
    <text x="412" y="135" text-anchor="middle" class="svg-sm">Firmware Não-Volátil</text>

    <rect x="496" y="86" width="224" height="74" rx="8" class="svg-box-teal"/>
    <text x="608" y="114" text-anchor="middle" class="svg-b">Controlador de Periféricos</text>
    <text x="608" y="132" text-anchor="middle" class="svg-sm">Teclado, Mouse, Monitor, HD,</text>
    <text x="608" y="147" text-anchor="middle" class="svg-sm">Impressora, Áudio, Modem</text>

    <rect x="90" y="180" width="630" height="18" rx="4" class="svg-pill"/>
    <text x="405" y="193" text-anchor="middle" class="svg-b">Barramento de Dados (bidirecional)</text>
  </svg>
</div>""",
    "m8-1": """
<div class="diagram-card">
  <div class="diagram-title">Elementos da Comunicação (Slide 3) e Pilha das 7 Camadas do Modelo OSI (Slide 5)</div>
  <svg viewBox="0 0 760 220" class="tech-svg" role="img" aria-label="Elementos da comunicação e 7 camadas do modelo OSI">
    <rect x="12" y="12" width="286" height="196" rx="10" class="svg-panel"/>
    <text x="155" y="34" text-anchor="middle" class="svg-h">Elementos da Comunicação</text>
    <rect x="24" y="64" width="76" height="44" rx="6" class="svg-box-blue"/>
    <text x="62" y="90" text-anchor="middle" class="svg-b">Emissor</text>
    <rect x="210" y="64" width="76" height="44" rx="6" class="svg-box-teal"/>
    <text x="248" y="90" text-anchor="middle" class="svg-b">Receptor</text>
    <rect x="108" y="76" width="94" height="20" rx="4" class="svg-box-amber"/>
    <text x="155" y="90" text-anchor="middle" class="svg-sm">Mensagem</text>
    <text x="155" y="128" text-anchor="middle" class="svg-sm">Meio Físico (cabo/ar/fibra)</text>
    <rect x="85" y="146" width="140" height="32" rx="6" class="svg-pill"/>
    <text x="155" y="166" text-anchor="middle" class="svg-b">Protocolo (Regras)</text>

    <rect x="314" y="12" width="434" height="196" rx="10" class="svg-panel"/>
    <text x="531" y="32" text-anchor="middle" class="svg-h">7 Camadas do Modelo OSI (ISO, 1977)</text>
    <rect x="332" y="42" width="398" height="20" rx="4" class="svg-box-blue"/>
    <text x="531" y="56" text-anchor="middle" class="svg-sm">7. Aplicação — Aplicativo propriamente dito (Browser, ERP)</text>
    <rect x="332" y="65" width="398" height="20" rx="4" class="svg-box-blue"/>
    <text x="531" y="79" text-anchor="middle" class="svg-sm">6. Apresentação — Criptografia, compressão, tradução de caracteres</text>
    <rect x="332" y="88" width="398" height="20" rx="4" class="svg-pill"/>
    <text x="531" y="102" text-anchor="middle" class="svg-sm">5. Sessão — Conexão, autenticação e tipo de comunicação</text>
    <rect x="332" y="111" width="398" height="20" rx="4" class="svg-box-teal"/>
    <text x="531" y="125" text-anchor="middle" class="svg-sm">4. Transporte — Qualidade de Serviço (QoS), sequenciamento</text>
    <rect x="332" y="134" width="398" height="20" rx="4" class="svg-box-green"/>
    <text x="531" y="148" text-anchor="middle" class="svg-sm">3. Rede — Roteamento e endereçamento lógico (IP)</text>
    <rect x="332" y="157" width="398" height="20" rx="4" class="svg-box-amber"/>
    <text x="531" y="171" text-anchor="middle" class="svg-sm">2. Enlace — Controle de fluxo e correção de erros entre máquinas</text>
    <rect x="332" y="180" width="398" height="20" rx="4" class="svg-box-alt"/>
    <text x="531" y="194" text-anchor="middle" class="svg-sm">1. Física — Aspectos mecânicos e elétricos (Ethernet) + Meio Físico</text>
  </svg>
</div>""",
    "m8-2": """
<div class="diagram-card">
  <div class="diagram-title">Correspondência Visual: Modelo OSI (7 Camadas) ↔ Modelo TCP/IP (Slides 5–6)</div>
  <svg viewBox="0 0 760 195" class="tech-svg" role="img" aria-label="Comparação entre camadas OSI e TCP/IP">
    <rect x="16" y="12" width="340" height="172" rx="10" class="svg-panel"/>
    <text x="186" y="32" text-anchor="middle" class="svg-h">Modelo OSI (7 Camadas)</text>
    <rect x="36" y="42" width="300" height="58" rx="6" class="svg-box-blue"/>
    <text x="186" y="60" text-anchor="middle" class="svg-sm">7. Aplicação</text>
    <text x="186" y="75" text-anchor="middle" class="svg-sm">6. Apresentação • 5. Sessão</text>
    <text x="186" y="91" text-anchor="middle" class="svg-sm">(Criptografia, compressão, autenticação)</text>
    <rect x="36" y="106" width="300" height="20" rx="4" class="svg-box-teal"/>
    <text x="186" y="120" text-anchor="middle" class="svg-sm">4. Transporte</text>
    <rect x="36" y="130" width="300" height="20" rx="4" class="svg-box-green"/>
    <text x="186" y="144" text-anchor="middle" class="svg-sm">3. Rede (IP) • 2. Enlace</text>
    <rect x="36" y="154" width="300" height="20" rx="4" class="svg-box-alt"/>
    <text x="186" y="168" text-anchor="middle" class="svg-sm">1. Física (Meio Físico)</text>

    <rect x="404" y="12" width="340" height="172" rx="10" class="svg-panel"/>
    <text x="574" y="32" text-anchor="middle" class="svg-h">Modelo TCP/IP (Padrão de Fato)</text>
    <rect x="424" y="42" width="300" height="58" rx="6" class="svg-box-blue"/>
    <text x="574" y="75" text-anchor="middle" class="svg-b">Aplicação (Browser, ERP, HTTP)</text>
    <rect x="424" y="106" width="300" height="20" rx="4" class="svg-box-teal"/>
    <text x="574" y="120" text-anchor="middle" class="svg-sm">Transporte (TCP — Host-a-host)</text>
    <rect x="424" y="130" width="146" height="20" rx="4" class="svg-box-green"/>
    <text x="497" y="144" text-anchor="middle" class="svg-sm">Internet (IP)</text>
    <rect x="578" y="130" width="146" height="20" rx="4" class="svg-box-amber"/>
    <text x="651" y="144" text-anchor="middle" class="svg-sm">Acesso à Rede</text>
    <rect x="424" y="154" width="300" height="20" rx="4" class="svg-box-alt"/>
    <text x="574" y="168" text-anchor="middle" class="svg-sm">Física (Par trançado, coaxial, fibra)</text>
  </svg>
</div>""",
    "m8-3": """
<div class="diagram-card">
  <div class="diagram-title">As 4 Topologias Comuns de Redes (Slide 7): Barramento, Estrela, Anel e Malha</div>
  <svg viewBox="0 0 760 180" class="tech-svg" role="img" aria-label="Topologias Barramento, Estrela, Anel e Malha">
    <rect x="12" y="12" width="175" height="156" rx="8" class="svg-panel"/>
    <text x="99" y="32" text-anchor="middle" class="svg-h">Barramento</text>
    <line x1="28" y1="92" x2="170" y2="92" class="svg-wire-hi"/>
    <line x1="52" y1="62" x2="52" y2="92" class="svg-wire"/>
    <line x1="99" y1="62" x2="99" y2="92" class="svg-wire"/>
    <line x1="146" y1="62" x2="146" y2="92" class="svg-wire"/>
    <line x1="74" y1="92" x2="74" y2="124" class="svg-wire"/>
    <line x1="124" y1="92" x2="124" y2="124" class="svg-wire"/>
    <rect x="44" y="50" width="16" height="14" rx="2" class="svg-box-blue"/>
    <rect x="91" y="50" width="16" height="14" rx="2" class="svg-box-blue"/>
    <rect x="138" y="50" width="16" height="14" rx="2" class="svg-box-blue"/>
    <rect x="66" y="122" width="16" height="14" rx="2" class="svg-box-blue"/>
    <rect x="116" y="122" width="16" height="14" rx="2" class="svg-box-blue"/>

    <rect x="199" y="12" width="175" height="156" rx="8" class="svg-panel"/>
    <text x="286" y="32" text-anchor="middle" class="svg-h">Estrela</text>
    <line x1="286" y1="96" x2="286" y2="54" class="svg-wire-hi"/>
    <line x1="286" y1="96" x2="328" y2="96" class="svg-wire-hi"/>
    <line x1="286" y1="96" x2="286" y2="138" class="svg-wire-hi"/>
    <line x1="286" y1="96" x2="244" y2="96" class="svg-wire-hi"/>
    <circle cx="286" cy="96" r="10" class="svg-box-amber"/>
    <rect x="278" y="44" width="16" height="14" rx="2" class="svg-box-teal"/>
    <rect x="326" y="89" width="16" height="14" rx="2" class="svg-box-teal"/>
    <rect x="278" y="136" width="16" height="14" rx="2" class="svg-box-teal"/>
    <rect x="230" y="89" width="16" height="14" rx="2" class="svg-box-teal"/>

    <rect x="386" y="12" width="175" height="156" rx="8" class="svg-panel"/>
    <text x="473" y="32" text-anchor="middle" class="svg-h">Anel</text>
    <circle cx="473" cy="96" r="36" fill="none" stroke="#3b82f6" stroke-width="2.5"/>
    <rect x="465" y="52" width="16" height="14" rx="2" class="svg-box-green"/>
    <rect x="502" y="89" width="16" height="14" rx="2" class="svg-box-green"/>
    <rect x="465" y="126" width="16" height="14" rx="2" class="svg-box-green"/>
    <rect x="428" y="89" width="16" height="14" rx="2" class="svg-box-green"/>

    <rect x="573" y="12" width="175" height="156" rx="8" class="svg-panel"/>
    <text x="660" y="32" text-anchor="middle" class="svg-h">Malha (Mesh)</text>
    <line x1="615" y1="62" x2="705" y2="62" class="svg-wire"/>
    <line x1="615" y1="62" x2="615" y2="130" class="svg-wire"/>
    <line x1="705" y1="62" x2="705" y2="130" class="svg-wire"/>
    <line x1="615" y1="130" x2="705" y2="130" class="svg-wire"/>
    <line x1="615" y1="62" x2="705" y2="130" class="svg-wire-hi"/>
    <line x1="705" y1="62" x2="615" y2="130" class="svg-wire-hi"/>
    <rect x="607" y="54" width="16" height="14" rx="2" class="svg-box-amber"/>
    <rect x="697" y="54" width="16" height="14" rx="2" class="svg-box-amber"/>
    <rect x="607" y="122" width="16" height="14" rx="2" class="svg-box-amber"/>
    <rect x="697" y="122" width="16" height="14" rx="2" class="svg-box-amber"/>
  </svg>
</div>""",
    "m8-4": """
<div class="diagram-card">
  <div class="diagram-title">Direção do Fluxo nos 3 Modos de Transmissão (Slides 13–15)</div>
  <svg viewBox="0 0 760 150" class="tech-svg" role="img" aria-label="Simplex, Half-duplex e Full-duplex">
    <rect x="12" y="12" width="236" height="126" rx="8" class="svg-panel"/>
    <text x="130" y="34" text-anchor="middle" class="svg-h">Simplex (1 Direção)</text>
    <rect x="28" y="56" width="54" height="32" rx="6" class="svg-box-blue"/>
    <text x="55" y="76" text-anchor="middle" class="svg-sm">Emissor</text>
    <line x1="86" y1="72" x2="168" y2="72" class="svg-wire-on"/>
    <polygon points="168,66 178,72 168,78" fill="#16a34a"/>
    <rect x="180" y="56" width="54" height="32" rx="6" class="svg-box-alt"/>
    <text x="207" y="76" text-anchor="middle" class="svg-sm">Receptor</text>
    <text x="130" y="114" text-anchor="middle" class="svg-sm">Ex.: Rádio e TV aberta</text>

    <rect x="262" y="12" width="236" height="126" rx="8" class="svg-panel"/>
    <text x="380" y="34" text-anchor="middle" class="svg-h">Half-duplex (Alternado)</text>
    <rect x="278" y="56" width="54" height="32" rx="6" class="svg-box-amber"/>
    <text x="305" y="76" text-anchor="middle" class="svg-sm">Estação A</text>
    <line x1="338" y1="64" x2="418" y2="64" class="svg-wire-hi"/>
    <polygon points="416,59 424,64 416,69" fill="#2563eb"/>
    <line x1="424" y1="80" x2="344" y2="80" class="svg-wire" stroke-dasharray="4,3"/>
    <polygon points="346,75 338,80 346,85" fill="#475569"/>
    <rect x="426" y="56" width="54" height="32" rx="6" class="svg-box-amber"/>
    <text x="453" y="76" text-anchor="middle" class="svg-sm">Estação B</text>
    <text x="380" y="114" text-anchor="middle" class="svg-sm">Ex.: Rádio amador (1 por vez)</text>

    <rect x="512" y="12" width="236" height="126" rx="8" class="svg-panel"/>
    <text x="630" y="34" text-anchor="middle" class="svg-h">Full-duplex (Simultâneo)</text>
    <rect x="528" y="56" width="54" height="32" rx="6" class="svg-box-green"/>
    <text x="555" y="76" text-anchor="middle" class="svg-sm">Host A</text>
    <line x1="588" y1="64" x2="668" y2="64" class="svg-wire-on"/>
    <polygon points="666,59 674,64 666,69" fill="#16a34a"/>
    <line x1="674" y1="80" x2="594" y2="80" class="svg-wire-on"/>
    <polygon points="596,75 588,80 596,85" fill="#16a34a"/>
    <rect x="676" y="56" width="54" height="32" rx="6" class="svg-box-green"/>
    <text x="703" y="76" text-anchor="middle" class="svg-sm">Host B</text>
    <text x="630" y="114" text-anchor="middle" class="svg-sm">Ex.: Telefone (ao mesmo tempo)</text>
  </svg>
</div>"""
}

FC2_EXERCISES = [
    {
        "id": "fc2-q1",
        "category": "Software & Tradutores",
        "slideRef": "FC 2 / Aula 11 — Slides 3–13 (Software Básico, SO, Time-sharing e GUI)",
        "stem": "Sobre a arquitetura de software e o comportamento dos Sistemas Operacionais apresentados nos slides de FC 2, assinale a alternativa CORRETA:",
        "options": [
            "O Software Básico compreende exclusivamente o Sistema Operacional, enquanto Compiladores e Interpretadores são classificados como Aplicativos de Uso Geral.",
            "Em um Sistema Operacional multiusuário, o recurso de Time-sharing compartilha ciclos da CPU na casa dos GHz entre vários terminais, alternando tarefas entre estados como Ativo e Pronto.",
            "Sistemas operacionais monotarefa são o padrão atual em desktops e servidores por executarem mais de uma atividade simultaneamente com menor latência.",
            "A principal função da Interface Gráfica (GUI) é exigir que o usuário memorize a sintaxe completa de comandos textuais antes de abrir qualquer janela.",
            "Aplicativos específicos, como editores de texto e planilhas eletrônicas, só podem ser utilizados para uma única finalidade contábil."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: No diagrama do Slide 4, o Software Básico divide-se em Sistema Operacional E Tradutores (Interpretador, Compilador e Montador).",
            "CERTA: Traduz fielmente os Slides 7 e 8/37 — Time-sharing compartilha ciclos de CPU (em GHz) entre múltiplos usuários/processos.",
            "ERRADA: Monotarefa só executa UMA atividade por vez; o padrão atual é MULTITAREFA (Slide 9/37).",
            "ERRADA: Pelo contrário, a GUI elimina a necessidade de lembrar a sintaxe dos comandos ao usar ícones, mouse, menus e janelas (Slides 10–13).",
            "ERRADA: Editores de texto e planilhas são Aplicativos de USO GERAL; Aplicativos Específicos são folha de pagamento, controle de estoque e contabilidade (Slides 26–27)."
        ]
    },
    {
        "id": "fc2-q2",
        "category": "Software & Tradutores",
        "slideRef": "FC 2 / Aula 11 — Slides 14–21 (Linguagens e Sintaxe vs. Semântica)",
        "stem": "Considere a instrução `a = 12;` escrita em Java e `mov ax, 12;` em Assembly. De acordo com os slides de Linguagens de Programação, é CORRETO afirmar:",
        "options": [
            "Sintaxe refere-se ao significado lógico da operação em memória, enquanto Semântica diz respeito apenas à grafia dos símbolos.",
            "Linguagem de máquina utiliza mnemônicos legíveis como `mov ax, 12;` para evitar uso de código binário pelo processador.",
            "Sintaxe é a forma de escrever a instrução dentro das regras gramaticais, Semântica é o significado (atribuir o valor), e linguagens de alto nível dispensam conhecimento intrínseco da máquina.",
            "SQL, Python e JavaScript são classificadas nos slides como linguagens de baixo nível por executarem diretamente no hardware.",
            "Uma linguagem de alto nível não possui vocabulário nem gramática definidos, dependendo apenas da interface gráfica."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Inverteu completamente os conceitos dos Slides 12–13: Sintaxe = forma de escrever; Semântica = significado.",
            "ERRADA: Mnemônicos como `mov ax, [14]` pertencem ao Baixo Nível/Assembly (Slide 21); Linguagem de Máquina é binário puro de 0s e 1s (Slide 20).",
            "CERTA: Resume com precisão os Slides 12–16 e 21–22 (Sintaxe vs. Semântica e características do Alto Nível).",
            "ERRADA: SQL, Python e JavaScript são exemplos explícitos de linguagens de ALTO NÍVEL nos Slides 14, 15 e 22.",
            "ERRADA: Toda linguagem de programação é formada por vocabulário (símbolos) e gramática (regras), segundo o Slide 12."
        ]
    },
    {
        "id": "fc2-q3",
        "category": "Software & Tradutores",
        "slideRef": "FC 2 / Aula 11 — Slides 16–19 (Tabela Resumo dos Tradutores)",
        "stem": "Comparando Interpretador, Compilador e Montador exatamente segundo a tabela 'Resumo dos tradutores' (Slide 19/37), qual opção está inteiramente correta?",
        "options": [
            "Interpretador traduz todas as instruções de uma vez, gera um arquivo Objeto e atinge desempenho melhor que o compilador.",
            "Compilador recebe arquivo Objeto como entrada, não detecta erros de sintaxe e independe de qualquer outro tradutor.",
            "Montador recebe o arquivo Fonte diretamente e tem desempenho inferior ao interpretador porque executa instrução por instrução.",
            "Interpretador traduz 1 instrução por vez sem arquivo de saída (erros de sintaxe na hora e desempenho menor), enquanto Compilador recebe Fonte→Objeto e Montador recebe Objeto→Executável.",
            "Tanto Interpretador quanto Compilador geram arquivos `.jar` executáveis sem fase intermediária de arquivo objeto."
        ],
        "correct": 3,
        "explanations": [
            "ERRADA: O Interpretador lê 1 instrução por vez, NÃO gera arquivo de saída (`-`) e possui desempenho MENOR (Slide 19).",
            "ERRADA: O Compilador recebe o arquivo FONTE (`.java`), gera OBJETO (`.class`), detecta erro de sintaxe na saída e depende do Montador na tabela do slide.",
            "ERRADA: Na tabela do Slide 19, o Montador recebe OBJETO como entrada, gera EXECUTÁVEL (`.jar`) e possui desempenho MELHOR.",
            "CERTA: Reproduz fielmente todas as linhas da tabela comparativa do Slide 19 (Interpretador, Compilador e Montador).",
            "ERRADA: Nos slides, `.java` → Compilador → `.class` (Objeto) → Montador → `.jar` (Executável); Interpretador não gera arquivo de saída."
        ]
    },
    {
        "id": "fc2-q4",
        "category": "Software & Tradutores",
        "slideRef": "FC 2 / Aula 11 — Slides 23–29 (Utilitários, Backup e Aplicativos)",
        "stem": "Um administrador precisa liberar espaço e proteger os dados de um servidor usando utilitários. Assinale a associação CORRETA com os conceitos dos slides:",
        "options": [
            "Compressão de dados (zip, gzip) reduz arquivos aplicando criptografia assimétrica OSI em vez de explorar padrões de repetições.",
            "Backup Incremental copia integralmente todos os arquivos do HD a cada execução, enquanto o Backup Completo copia apenas arquivos modificados.",
            "Desfragmentadores marcam setores defeituosos, enquanto Recuperadores reorganizam fisicamente todos os arquivos válidos.",
            "Utilitários devem obrigatoriamente ser produzidos pelo mesmo fabricante do Sistema Operacional e nunca vêm separados dele.",
            "Ferramentas de disco (formatadores, desfragmentadores, recuperadores), compressão por padrões de repetições, hibernação e backups (completo e incremental) compõem os Utilitários."
        ],
        "correct": 4,
        "explanations": [
            "ERRADA: Pelo Slide 24/37, ferramentas de compressão comprimem e restauram dados baseando-se em PADRÕES DE REPETIÇÕES.",
            "ERRADA: Inverteu! Completo copia TODO o conteúdo; Incremental copia SOMENTE os arquivos modificados (Slide 25).",
            "ERRADA: Desfragmentadores reorganizam os arquivos no disco; Recuperadores marcam ou recuperam setores defeituosos (Slides 23–24).",
            "ERRADA: O Slide 23 afirma textualmente que utilitários PODEM ou não vir com o SO e PODEM ou não ser do mesmo fabricante.",
            "CERTA: Cobre exatamente os Slides 23, 24 e 25 sobre Utilitários."
        ]
    },
    {
        "id": "fc2-q5",
        "category": "Org. Computadores & CPU",
        "slideRef": "FC 2 / Aula 11 — Slide 31 (Arquitetura de von Neumann)",
        "stem": "No diagrama clássico da Arquitetura de 'von Neumann' (Slide 31/37), quais blocos compõem a CPU e quais são os três barramentos que interligam CPU, RAM, ROM e Controladores de Periféricos?",
        "options": [
            "A CPU contém RAM e ROM; e os barramentos são USB, PCI Express e HDMI.",
            "A CPU é formada pela Unidade de Lógica e Aritmética (ULA) e pela Unidade de Controle (UC); os três barramentos são Controle, Endereço e Dados.",
            "A CPU contém apenas o Controlador de Periféricos; os barramentos são Aplicação, Transporte e Rede.",
            "A CPU integra disco rígido e placa de vídeo; o único barramento existente é o Barramento de Dados unidirecional.",
            "A Unidade de Controle vive dentro da Memória ROM, fora da CPU, e se comunica apenas com a impressora."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: RAM e ROM ficam fora da caixa da CPU no esquema de von Neumann, e USB/PCIe são interfaces/slots de E/S, não os 3 barramentos centrais.",
            "CERTA: Descreve exatamente o diagrama do Slide 31 — CPU (ULA + UC) ligada à RAM, ROM e Controladores via Barramentos de Controle, Endereço e Dados.",
            "ERRADA: Aplicação, Transporte e Rede são camadas dos modelos OSI/TCP-IP, não barramentos da arquitetura de von Neumann.",
            "ERRADA: Há três barramentos distintos no esquema (Controle, Endereço e Dados), e o de Dados trafega nos dois sentidos.",
            "ERRADA: A UC é um dos dois blocos principais dentro da própria CPU."
        ]
    },
    {
        "id": "fc2-q6",
        "category": "Org. Computadores & CPU",
        "slideRef": "FC 2 / Aula 11 — Slides 32–34 (Instruções da CPU, RISC vs. CISC)",
        "stem": "Ao comparar arquiteturas de processadores RISC e CISC conforme os Slides 32 a 34/37, qual alternativa está CORRETA?",
        "options": [
            "RISC (ex.: Intel Pentium e AMD) utiliza um conjunto amplo e redundante de instruções, resultando em programas menores.",
            "CISC (ex.: ARM e IBM PowerPC) reduz as instruções ao mínimo possível para tornar cada instrução muito otimizada.",
            "A instrução binária é decodificada e executada pela Unidade de Controle; na tecnologia RISC o conjunto é reduzido e otimizado (ARM, PowerPC), gerando programas mais extensos que no CISC (Intel, AMD).",
            "Toda instrução da CPU exige obrigatoriamente 3 parâmetros binários e não pode ter 0 ou 1 parâmetro.",
            "Em arquiteturas CISC, a ULA decodifica diretamente os comandos sem participação da Unidade de Controle."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Intel/Pentium/AMD são exemplos de CISC, e conjunto reduzido/otimizado pertence ao RISC.",
            "ERRADA: ARM e PowerPC são RISC, e conjunto amplo (redundância) é CISC.",
            "CERTA: Junta com exatidão os Slides 32, 33 e 34 (papel da UC, RISC = conjunto reduzido / programas mais extensos [ARM/PowerPC], CISC = conjunto amplo / programas menores [Intel/AMD]).",
            "ERRADA: Segundo o Slide 32, uma instrução pode ter 0, 1 ou mais parâmetros.",
            "ERRADA: Quem decodifica e comanda a execução da instrução é a Unidade de Controle (UC) da CPU."
        ]
    },
    {
        "id": "fc2-q7",
        "category": "Org. Computadores & CPU",
        "slideRef": "FC 2 / Aula 11 — Slides 35–36 (IPS e FLOPS)",
        "stem": "Sobre as unidades de desempenho IPS e FLOPS apresentadas nos Slides 35 e 36/37, assinale a alternativa CORRETA:",
        "options": [
            "IPS mede apenas a frequência da tomada elétrica em Hertz, enquanto FLOPS mede a capacidade em bytes da memória RAM.",
            "Um supercomputador na casa de 1 petaFLOPS executa 10⁹ operações de ponto flutuante por segundo (bilhões), enquanto gigaFLOPS equivale a 10¹⁵.",
            "kIPS significa 10¹² instruções por segundo e é mais moderna e representativa para supercomputação que o FLOPS.",
            "IPS indica quantas instruções a CPU executa por segundo (kIPS, MIPS, GIPS), enquanto FLOPS (mais moderna e significativa) mede operações de ponto flutuante por segundo (kilo 10³ até peta 10¹⁵).",
            "Os prefixos kiloFLOPS, megaFLOPS e teraFLOPS indicam, nessa ordem, 10⁶, 10⁹ e 10¹⁵ operações por segundo."
        ],
        "correct": 3,
        "explanations": [
            "ERRADA: IPS = Instructions Per Second; FLOPS = FLoating-point Operations Per Second (Slide 35).",
            "ERRADA: PetaFLOPS = 10¹⁵ e GigaFLOPS = 10⁹ (tabela do Slide 36).",
            "ERRADA: O Slide 35 afirma que FLOPS é a unidade mais moderna e significativa, não IPS.",
            "CERTA: Traduz fielmente os Slides 35 e 36 (definições de IPS/FLOPS e tabela de potências kilo 10³, mega 10⁶, giga 10⁹, tera 10¹², peta 10¹⁵).",
            "ERRADA: Na tabela do Slide 36, kiloFLOPS = 10³, megaFLOPS = 10⁶, teraFLOPS = 10¹²."
        ]
    },
    {
        "id": "fc2-q8",
        "category": "Org. Computadores & CPU",
        "slideRef": "FC 2 / Aula 11 — Slide 37 (Microprocessador, Microcomputador e Microcontrolador)",
        "stem": "Um projeto de automação industrial embarcada precisa ler sensores analógicos e se comunicar por portas seriais/paralelas integradas em um único chip. Qual componente atende exatamente à definição do Slide 37/37?",
        "options": [
            "Microcontrolador — pois integra no mesmo chip um microprocessador junto a conversores AD, portas seriais/paralelas etc., sendo usado em hardware embarcado.",
            "Barramento AGP — pois contém placa de som e compilador Java integrados no monitor.",
            "Microcomputador — termo restrito exclusivamente a chips sem memória e sem portas de entrada/saída.",
            "Montador `.jar` — responsável por converter fisicamente sinais analógicos em portas paralelas na fonte ATX.",
            "Apenas um processador CISC puro de desktop sem quaisquer elementos periféricos integrados."
        ],
        "correct": 0,
        "explanations": [
            "CERTA: Cita literalmente o Slide 37/37 — Microcontrolador = microprocessador + elementos integrados no chip (conversores AD, portas seriais e paralelas) para hardware embarcado.",
            "ERRADA: AGP é slot de vídeo legado na placa-mãe; não é um chip de automação embarcada.",
            "ERRADA: Microcomputador é um computador completo cuja CPU é um microprocessador (Slide 37).",
            "ERRADA: Montador é software tradutor, não circuito físico integrado.",
            "ERRADA: Um microprocessador puro sozinho não traz conversores AD e controladores embarcados integrados como o microcontrolador."
        ]
    },
    {
        "id": "fc2-q9",
        "category": "Redes & Internet",
        "slideRef": "FC 2 / Aula 12 — Slides 3–6 (Elementos da Comunicação, OSI e TCP/IP)",
        "stem": "Analise os Elementos da Comunicação e os modelos OSI e TCP/IP da Aula 12. Qual afirmação está CORRETA?",
        "options": [
            "O Modelo OSI (ISO, 1977) possui 5 camadas e substituiu completamente o TCP/IP na Internet atual.",
            "O Modelo OSI possui 7 camadas e surgiu antes de qualquer rede existir; por isso, na prática, o OSI é o padrão de fato e o TCP/IP nunca foi implementado.",
            "Os 5 elementos da comunicação são Emissor, Receptor, Mensagem, Meio Físico e Protocolo; o Modelo OSI (ISO, 1977) tem 7 camadas e veio depois da realidade, sendo o TCP/IP o padrão de fato.",
            "No modelo OSI, criptografia e compressão ficam na camada Física, enquanto roteamento IP pertence à camada de Sessão.",
            "No modelo TCP/IP, a camada de Enlace de dados foi renomeada para camada de Apresentação."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: O Modelo OSI tem 7 camadas (Slide 4) e é o TCP/IP que é o padrão de fato.",
            "ERRADA: O Slide 4 declara expressamente: 'O modelo [OSI] veio depois da realidade; o modelo TCP/IP é o padrão de fato'.",
            "CERTA: Sintetiza com exatidão os Slides 3, 4 e 5 da Aula 12.",
            "ERRADA: Criptografia/compressão pertencem à Apresentação (camada 6); roteamento IP pertence à camada de Rede (camada 3) — Slide 5.",
            "ERRADA: No diagrama TCP/IP do Slide 6, a função de Enlace aparece como 'Acesso à rede' (e não Apresentação)."
        ]
    },
    {
        "id": "fc2-q10",
        "category": "Redes & Internet",
        "slideRef": "FC 2 / Aula 12 — Slide 5 vs. Slide 6 (Camadas OSI e TCP/IP)",
        "stem": "Um engenheiro está implementando controle de fluxo/correção de erros entre máquinas adjacentes e roteamento IP entre redes distintas. Em quais camadas do Modelo OSI (Slide 5) e do Modelo TCP/IP (Slide 6) essas duas tarefas operam, respectivamente?",
        "options": [
            "No OSI: Transporte e Aplicação; no TCP/IP: Física e Transporte.",
            "No OSI: Apresentação (6) e Sessão (5); no TCP/IP: ambas ficam dentro de Aplicação.",
            "No OSI: Física (1) e Apresentação (6); no TCP/IP: Transporte e Física.",
            "No OSI: Enlace (2) para controle de fluxo/erros entre máquinas e Rede (3) para roteamento IP; no TCP/IP: Acesso à Rede e Internet (IP).",
            "Tanto no OSI quanto no TCP/IP, nenhuma camada realiza controle de fluxo nem endereçamento IP."
        ],
        "correct": 3,
        "explanations": [
            "ERRADA: Transporte cuida de QoS/sequenciamento host-a-host; Física cuida de aspectos elétricos/mecânicos.",
            "ERRADA: Apresentação trata de criptografia/compressão/caracteres e Sessão trata de conexão/autenticação.",
            "ERRADA: Trocou completamente as funções das camadas.",
            "CERTA: Corresponde palavra por palavra aos rótulos dos diagramas OSI (Slide 5) e TCP/IP (Slide 6).",
            "ERRADA: Enlace/Acesso à rede e Rede/Internet existem exatamente para essas funções nos dois diagramas."
        ]
    },
    {
        "id": "fc2-q11",
        "category": "Redes & Internet",
        "slideRef": "FC 2 / Aula 12 — Slides 7–11 (Topologias e LAN/MAN/WAN)",
        "stem": "Assinale a alternativa que associa CORRETAMENTE as topologias e a classificação pelo tamanho (LAN, MAN e WAN) descritas nos Slides 7 a 11 da Aula 12:",
        "options": [
            "LAN alcança acima de 100 km (ex.: Internet); MAN cobre até 180 metros sem repetidor; e na topologia Estrela todos os nós dependem de um único anel circular.",
            "LAN (Rede Local) cobre 180 m sem repetidor ou até 10 km com repetidores (10 Mbps Ethernet, 100 Mbps Fast-Ethernet, 1 Gbps Gigabit); MAN cobre 10 a 100 km (ex.: TV a cabo); WAN ultrapassa 100 km (ex.: Internet).",
            "WAN utiliza apenas topologia Barramento com taxas máximas de 10 Mbps para ligar dois computadores na mesma sala.",
            "As únicas quatro topologias existentes no Slide 7 são Árvore, Híbrida, Satélite e Token-Ring sem Malha nem Estrela.",
            "Na topologia Malha cada computador conecta-se a um único ponto central sem caminhos alternativos, enquanto na Estrela todos se ligam diretamente entre si."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Inverteu completamente os alcances (LAN = curta distância; WAN = >100 km) e confundiu Estrela com Anel.",
            "CERTA: Bate exatamente com os Slides 7, 8 e 11 da Aula 12 (distâncias, taxas Ethernet/Fast/Gigabit e exemplos de MAN/WAN).",
            "ERRADA: WAN é Rede de Longa Distância acima de 100 km (ex.: Internet), não ligação na mesma sala.",
            "ERRADA: As quatro topologias mostradas no Slide 7 são Barramento, Estrela, Anel e Malha.",
            "ERRADA: Inverteu Estrela (nó central) com Malha (múltiplos caminhos interligados entre nós)."
        ]
    },
    {
        "id": "fc2-q12",
        "category": "Redes & Internet",
        "slideRef": "FC 2 / Aula 12 — Slides 13–15 (Modos de Transmissão)",
        "stem": "Relacione os três Modos de Transmissão (Simplex, Half-duplex e Full-duplex) aos respectivos exemplos citados na Aula 12 e assinale a resposta CORRETA:",
        "options": [
            "Simplex: telefone (duas direções ao mesmo tempo) | Half-duplex: rádio e TV (uma direção) | Full-duplex: rádio amador (um de cada vez).",
            "Simplex: rádio amador (um de cada vez) | Half-duplex: rádio e TV | Full-duplex: cabo coaxial sem protocolo.",
            "Simplex: uma única direção (ex.: rádio e TV) | Half-duplex: duas direções, mas um de cada vez (ex.: rádio amador) | Full-duplex: duas direções ao mesmo tempo (ex.: telefone).",
            "Half-duplex e Full-duplex são sinônimos exatos, pois ambos transmitem simultaneamente sem precisar aguardar o outro lado.",
            "No modo Simplex ambos os computadores transmitem e recebem ao mesmo tempo em canais bidirecionais."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Trocou os três modos entre si!",
            "ERRADA: Confundiu Simplex com Half-duplex e citou cabo (meio físico) como modo Full-duplex.",
            "CERTA: Traduz literalmente os Slides 13, 14 e 15 de Redes de Computadores e Internet.",
            "ERRADA: Half-duplex é alternado ('um de cada vez'); apenas Full-duplex é simultâneo ('ao mesmo tempo').",
            "ERRADA: Simplex opera em uma única direção fixa (Slide 13)."
        ]
    }
]

FC2_TRACERS = [
    {
        "mod": "Módulo 7 • Tradutores & Time-Sharing (Slides 8 e 16–19)",
        "title": "Do Código-Fonte ao Executável (Compilador → Montador) + Time-Sharing em GHz",
        "desc": "Acompanhe como um programa sai do código-fonte (.java), passa pelos tradutores do Software Básico e compartilha ciclos de CPU entre múltiplos usuários.",
        "steps": [
            {
                "stepTitle": "Passo 1 — Escrita em Linguagem de Alto Nível (Sintaxe + Semântica)",
                "explain": "O programador escreve o código-fonte (.java) usando vocabulário e gramática legíveis (ex.: `a = 12;`), sem lidar diretamente com registradores binários.",
                "nodes": [
                    {"name": "Código-Fonte", "val": "App.java", "active": True},
                    {"name": "Compilador", "val": "Aguardando", "active": False},
                    {"name": "Objeto (.class)", "val": "—", "active": False},
                    {"name": "Montador (.jar)", "val": "—", "active": False},
                    {"name": "SO (Time-sharing)", "val": "Ocioso", "active": False},
                    {"name": "CPU (GHz)", "val": "Livre", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 2 — Compilador lê TODAS as instruções e gera Objeto",
                "explain": "Diferente do Interpretador (1 linha por vez), o Compilador analisa todo o arquivo Fonte, valida sintaxe na saída e gera o arquivo Objeto (.class).",
                "nodes": [
                    {"name": "Código-Fonte", "val": "App.java (lido)", "active": False},
                    {"name": "Compilador", "val": "Traduzindo tudo", "active": True},
                    {"name": "Objeto (.class)", "val": "App.class gerado!", "active": True},
                    {"name": "Montador (.jar)", "val": "Aguardando", "active": False},
                    {"name": "SO (Time-sharing)", "val": "Gerenciando", "active": False},
                    {"name": "CPU (GHz)", "val": "Exec. compilador", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 3 — Montador anexa bibliotecas e gera Executável",
                "explain": "Conforme Slide 18, o Montador recebe o arquivo Objeto (dependência do Compilador), anexa funções de bibliotecas e produz o programa executável (.jar).",
                "nodes": [
                    {"name": "Código-Fonte", "val": "App.java", "active": False},
                    {"name": "Compilador", "val": "Concluído", "active": False},
                    {"name": "Objeto (.class)", "val": "Entrada do Montador", "active": True},
                    {"name": "Montador (.jar)", "val": "App.jar (Executável!)", "active": True},
                    {"name": "SO (Time-sharing)", "val": "Aloca na RAM", "active": False},
                    {"name": "CPU (GHz)", "val": "Pronto p/ rodar", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 4 — Sistema Operacional ativa Time-Sharing (User 5 Active)",
                "explain": "Em ambiente multiusuário, o SO divide o tempo da CPU em fatias rápidas na escala de GHz: User 5 entra em Active State enquanto outros aguardam em Ready State.",
                "nodes": [
                    {"name": "Código-Fonte", "val": "—", "active": False},
                    {"name": "Compilador", "val": "—", "active": False},
                    {"name": "Objeto (.class)", "val": "—", "active": False},
                    {"name": "Montador (.jar)", "val": "Carregado na RAM", "active": False},
                    {"name": "SO (Time-sharing)", "val": "Fatias em GHz", "active": True},
                    {"name": "CPU (GHz)", "val": "User 5 [ACTIVE]", "active": True}
                ]
            },
            {
                "stepTitle": "Passo 5 — Alternância de Ciclos para User 6 (Multitarefa fluida)",
                "explain": "Milissegundos depois, User 5 volta para Ready State e User 6 assume a CPU. Todos os usuários sentem execução contínua graças à velocidade em GHz.",
                "nodes": [
                    {"name": "Código-Fonte", "val": "—", "active": False},
                    {"name": "Compilador", "val": "—", "active": False},
                    {"name": "Objeto (.class)", "val": "—", "active": False},
                    {"name": "Montador (.jar)", "val": "Desempenho Melhor", "active": False},
                    {"name": "SO (Time-sharing)", "val": "Troca de contexto", "active": True},
                    {"name": "CPU (GHz)", "val": "User 6 [ACTIVE]", "active": True}
                ]
            }
        ]
    },
    {
        "mod": "Módulo 8 • Pilha de Redes OSI & TCP/IP (Slides 3–6 e 13–15)",
        "title": "Jornada do Pacote: Aplicação (Camada 7) → Meio Físico → Receptor",
        "desc": "Veja como uma mensagem percorre as 7 camadas do Modelo OSI (e equivalência TCP/IP) do Emissor até o Receptor sobre o Meio Físico.",
        "steps": [
            {
                "stepTitle": "Passo 1 — Camada 7 (Aplicação): Usuário dispara a Mensagem",
                "explain": "No browser ou ERP (Aplicação, tanto no OSI quanto no TCP/IP), o Emissor cria a requisição a ser enviada.",
                "nodes": [
                    {"name": "7. Aplicação", "val": "Browser envia req.", "active": True},
                    {"name": "6–5. Apres./Sessão", "val": "Aguardando", "active": False},
                    {"name": "4. Transporte (TCP)", "val": "—", "active": False},
                    {"name": "3. Rede (IP)", "val": "—", "active": False},
                    {"name": "2. Enlace", "val": "—", "active": False},
                    {"name": "1. Física / Meio", "val": "—", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 2 — Camadas 6 e 5 (Apresentação e Sessão)",
                "explain": "Apresentação (6) aplica criptografia, compressão e tradução de caracteres; Sessão (5) garante conexão e autenticação. (No TCP/IP, tudo isso já integra a Aplicação.)",
                "nodes": [
                    {"name": "7. Aplicação", "val": "Dados prontos", "active": False},
                    {"name": "6–5. Apres./Sessão", "val": "Cripto + Auth OK", "active": True},
                    {"name": "4. Transporte (TCP)", "val": "Aguardando", "active": False},
                    {"name": "3. Rede (IP)", "val": "—", "active": False},
                    {"name": "2. Enlace", "val": "—", "active": False},
                    {"name": "1. Física / Meio", "val": "—", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 3 — Camada 4 (Transporte / TCP)",
                "explain": "Garante comunicação host-a-host, Qualidade de Serviço (QoS) e sequenciamento dos segmentos.",
                "nodes": [
                    {"name": "7. Aplicação", "val": "Payload", "active": False},
                    {"name": "6–5. Apres./Sessão", "val": "Protegido", "active": False},
                    {"name": "4. Transporte (TCP)", "val": "QoS + Seq. #1", "active": True},
                    {"name": "3. Rede (IP)", "val": "Aguardando", "active": False},
                    {"name": "2. Enlace", "val": "—", "active": False},
                    {"name": "1. Física / Meio", "val": "—", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 4 — Camada 3 (Rede / Internet IP)",
                "explain": "Adiciona endereçamento IP de origem/destino e define o roteamento através de LANs, MANs ou WANs (acima de 100 km).",
                "nodes": [
                    {"name": "7. Aplicação", "val": "Payload", "active": False},
                    {"name": "6–5. Apres./Sessão", "val": "Protegido", "active": False},
                    {"name": "4. Transporte (TCP)", "val": "Segmento TCP", "active": False},
                    {"name": "3. Rede (IP)", "val": "Rota + IP Destino", "active": True},
                    {"name": "2. Enlace", "val": "Aguardando", "active": False},
                    {"name": "1. Física / Meio", "val": "—", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 5 — Camada 2 (Enlace / Acesso à Rede)",
                "explain": "Executa controle de fluxo e correção de erros entre máquinas vizinhas na mesma topologia (ex.: Estrela).",
                "nodes": [
                    {"name": "7. Aplicação", "val": "Payload", "active": False},
                    {"name": "6–5. Apres./Sessão", "val": "Protegido", "active": False},
                    {"name": "4. Transporte (TCP)", "val": "Segmento", "active": False},
                    {"name": "3. Rede (IP)", "val": "Pacote IP", "active": False},
                    {"name": "2. Enlace", "val": "Quadro + CRC OK", "active": True},
                    {"name": "1. Física / Meio", "val": "Pronto p/ envio", "active": False}
                ]
            },
            {
                "stepTitle": "Passo 6 — Camada 1 (Física) & Meio Físico em Modo Full-Duplex",
                "explain": "Sinais elétricos ou ópticos trafegam pelo par trançado, coaxial ou fibra óptica em modo Full-duplex (ida e volta simultâneas).",
                "nodes": [
                    {"name": "7. Aplicação", "val": "Emissor →", "active": False},
                    {"name": "6–5. Apres./Sessão", "val": "→", "active": False},
                    {"name": "4. Transporte (TCP)", "val": "→", "active": False},
                    {"name": "3. Rede (IP)", "val": "→", "active": False},
                    {"name": "2. Enlace", "val": "→", "active": False},
                    {"name": "1. Física / Meio", "val": "Bits no cabo/fibra!", "active": True}
                ]
            },
            {
                "stepTitle": "Passo 7 — Receptor Desencapsula (1 → 7) e Entrega ao App",
                "explain": "No Receptor, o processo ocorre de baixo para cima até a camada 7 entregar a mensagem original limpa ao aplicativo de destino.",
                "nodes": [
                    {"name": "7. Aplicação", "val": "ENTREGUE NO DESTINO!", "active": True},
                    {"name": "6–5. Apres./Sessão", "val": "Descriptografado", "active": True},
                    {"name": "4. Transporte (TCP)", "val": "Reordenado", "active": False},
                    {"name": "3. Rede (IP)", "val": "IP conferido", "active": False},
                    {"name": "2. Enlace", "val": "Sem erros", "active": False},
                    {"name": "1. Física / Meio", "val": "Recebido", "active": False}
                ]
            }
        ]
    }
]
