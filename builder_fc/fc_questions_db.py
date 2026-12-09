"""20 questões inéditas A–E (db-31 a db-50) para completar o Banco de Dados de 50 Questões
junto às 30 questões originais (db-01 a db-30), cobrindo todos os 8 módulos do Guia de FC."""
from __future__ import annotations

EXTRA_DB_QUESTIONS = [
    # --- Complemento Módulos 3–6 (db-31 a db-35) ---
    {
        "id": "db-31",
        "module": "3. Bits e Armazenamentos",
        "moduleId": "mod3",
        "slideRef": "Pasta FC / Aula 07 — Conversão Decimal → Binário & Pesos Posicionais",
        "stem": "Converta o número decimal 53 para a notação binária posicional (divisões sucessivas por 2) e depois para hexadecimal. Qual é o par CORRETO?",
        "options": [
            "110101₂ e 35₁₆",
            "101101₂ e 2D₁₆",
            "111001₂ e 39₁₆",
            "110011₂ e 33₁₆",
            "101011₂ e 2B₁₆"
        ],
        "correct": 0,
        "explanations": [
            "CERTA: 32 + 16 + 4 + 1 = 53 → 110101₂; agrupando em nibbles de 4 bits da direita para a esquerda: 0011 (3) e 0101 (5) = 35₁₆.",
            "ERRADA: 101101₂ equivale a 32 + 8 + 4 + 1 = 45 (e 2D₁₆), não 53.",
            "ERRADA: 111001₂ equivale a 32 + 16 + 8 + 1 = 57 (39₁₆).",
            "ERRADA: 110011₂ equivale a 32 + 16 + 2 + 1 = 51 (33₁₆).",
            "ERRADA: 101011₂ equivale a 32 + 8 + 2 + 1 = 43 (2B₁₆)."
        ]
    },
    {
        "id": "db-32",
        "module": "4. Portas Lógicas e Memória",
        "moduleId": "mod4",
        "slideRef": "Pasta FC / Aula 08 — Portas Lógicas & Flip-Flop",
        "stem": "Aplicando entradas binárias A = 1 e B = 1 simultaneamente às portas AND, OR e XOR, e considerando um circuito Flip-Flop em repouso (0, 0) guardando o bit 1, quais serão respectivamente as saídas das três portas e o estado do Flip-Flop?",
        "options": [
            "AND = 1, OR = 1, XOR = 1; Flip-Flop zera automaticamente para 0.",
            "AND = 0, OR = 1, XOR = 0; Flip-Flop oscila entre 0 e 1.",
            "AND = 1, OR = 1, XOR = 0; Flip-Flop mantém o bit 1 armazenado graças ao laço de realimentação.",
            "AND = 1, OR = 0, XOR = 1; Flip-Flop mantém o bit apenas se estiver em 0.",
            "AND = 0, OR = 0, XOR = 1; Flip-Flop exige pulso contínuo na entrada inferior para segurar 1."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: XOR de entradas IGUAIS (1,1) resulta em 0; além disso, em repouso (0,0) o Flip-Flop preserva o bit atual.",
            "ERRADA: AND de (1,1) vale 1, e o Flip-Flop não oscila em repouso (0,0).",
            "CERTA: Para (1,1), AND=1, OR=1 e XOR=0 (entradas iguais → 0); em repouso (0,0), o Flip-Flop sustenta indefinidamente o último bit gravado.",
            "ERRADA: OR(1,1) é 1 e XOR(1,1) é 0.",
            "ERRADA: Pulso na entrada inferior (0,1) zera o Flip-Flop para 0."
        ]
    },
    {
        "id": "db-33",
        "module": "4. Portas Lógicas e Memória",
        "moduleId": "mod4",
        "slideRef": "Pasta FC / Aula 08 — Organização da Memória Principal (RAM)",
        "stem": "Quantos bytes exatos possui uma memória de 4 KB na organização binária padrão dos slides, e qual propriedade garante que acessar o endereço 3.900 leve o mesmo tempo que acessar o endereço 2?",
        "options": [
            "4.000 bytes; Acesso Sequencial por fita.",
            "4.096 bytes; Acesso Aleatório (RAM).",
            "4.096 bits; Acesso em Bloco de dióxido de silício.",
            "32.768 bytes; Acesso Volátil por registradores.",
            "1.024 bytes; Acesso Associativo por setor magnético."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Computadores usam potências de 2 (1 KB = 2¹⁰ = 1.024 B), e acesso sequencial exige percorrer células anteriores.",
            "CERTA: 4 × 1.024 = 4.096 bytes, e a propriedade de Acesso Aleatório (Random Access) lê qualquer endereço diretamente em tempo equivalente.",
            "ERRADA: 4 KB são 4.096 BYTES (ou 32.768 bits), não 4.096 bits.",
            "ERRADA: 32.768 é o total de BITS em 4 KB (4.096 × 8), não de bytes.",
            "ERRADA: 1.024 bytes corresponde a 1 KB, não 4 KB."
        ]
    },
    {
        "id": "db-34",
        "module": "5. Hardware, CPU e Placa-Mãe",
        "moduleId": "mod5",
        "slideRef": "Pasta FC / Aula 09 — Ponte Norte, Ponte Sul, BIOS/UEFI e Cache",
        "stem": "Durante a inicialização e operação do computador, qual associação entre componente e responsabilidade está INTEIRAMENTE correta segundo os slides de Hardware?",
        "options": [
            "Ponte Sul liga diretamente a CPU à memória RAM DDR4 e ao slot AGP/PCIe de vídeo de alta velocidade.",
            "O programa POST testa os componentes na partida emitindo bips em erro; a Ponte Norte conecta vias rápidas (RAM/vídeo); e a Cache SRAM (~5–7 ns) acelera dados frequentes entre RAM e CPU.",
            "A Cache L1/L2/L3 utiliza memória não-volátil igual à ROM para preservar o sistema operacional quando falta luz.",
            "A UEFI surgiu em 1998 já incapaz de emular BIOS legado e abolindo completamente o uso de mouse no setup.",
            "A pilha de botão CR2032 alimenta os módulos DDR4 para evitar que a RAM perca dados ao desligar o PC."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Vias rápidas (CPU ↔ RAM ↔ AGP/PCIe) são conectadas pela PONTE NORTE; a Ponte Sul gerencia periféricos lentos (USB, discos, CMOS).",
            "CERTA: Reúne com precisão os papéis de POST (beeps), Ponte Norte (alta velocidade) e Cache SRAM (~5–7 ns).",
            "ERRADA: Cache (L1/L2/L3) é SRAM VOLÁTIL — apaga ao cortar energia.",
            "ERRADA: A UEFI trouxe justamente interface gráfica com suporte a MOUSE no setup e emula BIOS legado para SOs antigos.",
            "ERRADA: A bateria CR2032 mantém o relógio de tempo real e as configurações da CMOS/SETUP, nunca os dados da RAM principal."
        ]
    },
    {
        "id": "db-35",
        "module": "6. Armazenamentos em Massa",
        "moduleId": "mod6",
        "slideRef": "Pasta FC / Aula 10 — Sistemas Magnéticos, Flash e Cartões SD",
        "stem": "Comparando mídia magnética (HD), mídia óptica (Blu-Ray) e memória Flash (Pen drive / SDXC), assinale a alternativa CORRETA segundo os Slides 10–19/20:",
        "options": [
            "Os setores das trilhas externas de um HD contêm mais bits do que os setores das trilhas internas próximas ao eixo.",
            "Cartões SD padrão suportam até 2 TB, enquanto cartões SDXC têm limite máximo de 2 GB.",
            "Unidades Flash aprisionam elétrons em dióxido de silício (SiO₂) por anos e resistem a choques mecânicos, porém discos ópticos oferecem maior confiabilidade para arquivamento de longo prazo.",
            "Na memória Flash, apagar 1 único byte ocorre isoladamente sem afetar células vizinhas nem causar desgaste ao dióxido de silício.",
            "Dispositivos off-line são aqueles conectados permanentemente à placa-mãe sem necessidade de intervenção humana."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Pelo Slide 10/20, TODOS os setores de um disco magnético têm o mesmo número de bits.",
            "ERRADA: Inverteu as capacidades dos slides: SD ≤ 2 GB, SDHC ≤ 32 GB e SDXC > 1 TB até 2 TB.",
            "CERTA: Traduz os Slides 11–18/20 — SiO₂ retém elétrons, Flash resiste a quedas, mas mídias ópticas são mais confiáveis em arquivamento prolongado.",
            "ERRADA: A Flash lê em unidade de 1 byte, mas APAGA apenas em blocos inteiros, desgastando o SiO₂ gradualmente.",
            "ERRADA: Estar conectado sem intervenção humana é a definição técnica de ON-LINE (Slide 5/20)."
        ]
    },
    # --- Módulo 7: Software e Organização de Computadores (db-36 a db-43) ---
    {
        "id": "db-36",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 3–6 (Arquitetura de Software e Tarefas do SO)",
        "stem": "Na arquitetura em camadas apresentada na Aula 11 de FC 2, qual sequência organiza corretamente os níveis de baixo para cima e define o papel essencial do Sistema Operacional?",
        "options": [
            "Aplicativos → Utilitários → Básicos → Hardware; o SO serve exclusivamente para desenhar janelas sem gerenciar arquivos ou RAM.",
            "Hardware → Básicos → Utilitários → Aplicativos; o SO gerencia processos, alocação de memória principal, sistema de arquivos e dispositivos de E/S (I/O).",
            "Utilitários → Hardware → Aplicativos → Básicos; o SO substitui a ULA na realização de somas matemáticas.",
            "Básicos → Hardware → Aplicativos → Utilitários; o SO é um aplicativo de uso específico voltado à contabilidade.",
            "Hardware → Aplicativos → Tradutores → Utilitários; o SO pertence ao grupo dos antivírus de disco."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: A ordem está invertida e o SO tem como funções principais gerenciar processos, RAM, arquivos e E/S.",
            "CERTA: Reproduz exatamente o diagrama do Slide 3 e os Slides 5–6 sobre o Sistema Operacional como gerenciador de recursos.",
            "ERRADA: O Hardware é sempre a camada mais inferior (base), e a ULA realiza operações aritméticas dentro da CPU.",
            "ERRADA: O SO é Software Básico, não Aplicativo de uso específico.",
            "ERRADA: Tradutores e SO compõem o Software Básico logo acima do Hardware."
        ]
    },
    {
        "id": "db-37",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 7–13 (Multi-usuário, Time-sharing, Multitarefa e GUI)",
        "stem": "Em um ambiente multiusuário onde vários terminais usam simultaneamente o mesmo computador, como a CPU atende a todos e qual vantagem a GUI oferece aos usuários finais?",
        "options": [
            "Por meio de Time-sharing (compartilhando ciclos de CPU na casa dos GHz entre estados Active e Ready); a GUI usa ícones, mouse, menus e janelas, eliminando a necessidade de lembrar sintaxe de comandos.",
            "Instalando um processador separado para cada janela aberta; a GUI exige que o usuário decore códigos Assembly para clicar com o mouse.",
            "Usando apenas sistemas monotarefa sem alternância de ciclos; a GUI funciona exclusivamente sem mouse ou ícones.",
            "Pelo apagamento de blocos de memória Flash a cada segundo; a GUI impede a sobreposição de janelas na tela.",
            "Bloqueando todos os dispositivos de I/O enquanto um único usuário digita; a GUI força uso exclusivo de linha de comando."
        ],
        "correct": 0,
        "explanations": [
            "CERTA: Traduz fielmente os Slides 7, 8, 10 e 13 da Aula 11 (Time-sharing em GHz + composição e papel da GUI).",
            "ERRADA: No multiusuário, O MESMO processador é compartilhado por vários usuários via Time-sharing.",
            "ERRADA: Monotarefa só executa uma atividade por vez; e ícones + mouse são pilares da GUI.",
            "ERRADA: Janelas sobrepostas fazem parte da composição oficial da GUI (Slide 12).",
            "ERRADA: Linha de comando sem menus/ícones caracteriza CLI, o oposto da GUI."
        ]
    },
    {
        "id": "db-38",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 12–22 (Linguagens: Alto, Baixo Nível e Máquina)",
        "stem": "Observe os exemplos dos slides: `0010 0001 1110`, `mov ax, [14]` e uma consulta em `SQL`/`Python`. A quais níveis de linguagem esses três exemplos pertencem, respectivamente?",
        "options": [
            "Alto nível, Linguagem de máquina e Baixo nível.",
            "Linguagem de máquina (binário), Baixo nível (Assembly/mnemônicos) e Alto nível (próxima à linguagem humana).",
            "Baixo nível, Alto nível e Código objeto `.class`.",
            "Todos pertencem à Linguagem de Máquina interpretada.",
            "Alto nível, GUI e Linguagem de Máquina."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Trocou completamente os três níveis.",
            "CERTA: Corresponde exatamente aos Slides 14, 15, 20, 21 e 22 da Aula 11.",
            "ERRADA: `0010 0001 1110` é código binário de máquina, e `SQL`/`Python` são alto nível.",
            "ERRADA: Mnemônicos e palavras humanas precisam ser traduzidos; só o código binário é executado diretamente pela CPU.",
            "ERRADA: GUI é interface gráfica com usuário, não nível de linguagem de programação."
        ]
    },
    {
        "id": "db-39",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 16–19 (Interpretador, Compilador e Montador)",
        "stem": "Qual afirmação descreve CORRETAMENTE uma diferença apontada no Slide 19 ('Resumo dos tradutores') sobre detecção de erros e desempenho?",
        "options": [
            "O Interpretador aponta erro de sintaxe apenas após gerar o arquivo `.jar`, tendo desempenho superior ao do Compilador.",
            "O Compilador detecta erros de sintaxe na hora (linha a linha) sem gerar arquivo de saída, enquanto o Montador gera o arquivo Objeto.",
            "O Interpretador detecta erros de sintaxe e execução 'na hora' e tem menor desempenho; Compilador e Montador processam todas as instruções e entregam melhor desempenho de execução.",
            "O Montador depende do Interpretador para anexar bibliotecas ao código-fonte não traduzido.",
            "Compiladores nunca apresentam erros de execução depois de gerar o arquivo objeto."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: O Interpretador não gera arquivo `.jar` e tem desempenho MENOR que Compilador/Montador.",
            "ERRADA: Apontar erro sem arquivo de saída é característica do Interpretador; o Compilador gera Objeto (`.class`) e o Montador gera Executável (`.jar`).",
            "CERTA: Bate 100% com todas as linhas da tabela do Slide 19/37.",
            "ERRADA: Na linha 'Dependência' do Slide 19, o Compilador relaciona-se ao Montador e o Montador ao Compilador — o Interpretador não tem dependência (`-`).",
            "ERRADA: A tabela do Slide 19 aponta claramente 'Erro de execução: Execução' no Compilador e 'No executável' no Montador."
        ]
    },
    {
        "id": "db-40",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 23–29 (Utilitários vs. Aplicativos)",
        "stem": "Assinale a alternativa em que TODOS os exemplos correspondem fielmente às categorias indicadas nos Slides 23 a 29/37:",
        "options": [
            "Utilitário: Folha de pagamento | Aplicativo de Uso Geral: Desfragmentador de disco | Aplicativo Específico: WinZip.",
            "Utilitário: Formatador, Antivírus e Backup Incremental | Aplicativo de Uso Geral: Planilhas e Editores de Texto | Aplicativo Específico: Controle de Estoque e Contabilidade.",
            "Utilitário: Compilador Java | Aplicativo de Uso Geral: Firmware BIOS | Aplicativo Específico: Planilha eletrônica.",
            "Utilitário: Hibernação | Aplicativo de Uso Geral: Folha de Pagamento | Aplicativo Específico: Navegador Web.",
            "Todas as opções acima são classificadas como Software Básico."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Misturou Aplicativo Específico (folha de pagamento) com Utilitários (desfragmentador, WinZip).",
            "CERTA: Cada item está exatamente na categoria definida nos Slides 23–27.",
            "ERRADA: Compilador é Software Básico (Tradutor) e BIOS é firmware na ROM.",
            "ERRADA: Folha de pagamento é Aplicativo Específico; Navegador/Editor são de Uso Geral.",
            "ERRADA: Software Básico limita-se ao SO e aos Tradutores."
        ]
    },
    {
        "id": "db-41",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 31–32 (von Neumann e Unidade de Controle)",
        "stem": "Em uma operação de soma com dois parâmetros executada na arquitetura de von Neumann, qual componente decodifica o código binário da instrução e por qual caminho os valores trafegam entre RAM e CPU?",
        "options": [
            "Quem decodifica é a Memória ROM; os valores trafegam exclusivamente pelo Barramento de Energia.",
            "Quem decodifica é o Controlador de Periféricos; os dados vão direto da impressora para a ULA sem barramento.",
            "Quem decodifica e comanda a execução é a Unidade de Controle (UC) da CPU; os dados trafegam pelo Barramento de Dados (acompanhados pelos barramentos de Endereço e Controle).",
            "Quem decodifica é o aplicativo de backup incremental; a RAM só se comunica com a ROM.",
            "Não existe decodificação em von Neumann porque instruções humanas em Java rodam sem conversão binária."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: A instrução é decodificada pela Unidade de Controle (UC) da CPU (Slide 32), e os três barramentos do Slide 31 são Controle, Endereço e Dados.",
            "ERRADA: O Controlador de Periféricos gerencia dispositivos externos (mouse, impressora, HD), não a decodificação de instruções da CPU.",
            "CERTA: Alinha perfeitamente o diagrama de von Neumann (Slide 31) com o texto sobre instruções da CPU (Slide 32).",
            "ERRADA: Backup incremental é software utilitário em nível de usuário.",
            "ERRADA: Toda operação da CPU possui código binário único de identificação (Slide 32)."
        ]
    },
    {
        "id": "db-42",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slides 33–36 (RISC, CISC, MIPS e FLOPS)",
        "stem": "Um supercomputador atual realiza trilhões a quatrilhões de operações de ponto flutuante por segundo (`teraFLOPS` e `petaFLOPS`). Sobre escalas FLOPS e tecnologias RISC/CISC (Slides 33–36), é CORRETO afirmar:",
        "options": [
            "teraFLOPS equivale a 10¹² e petaFLOPS a 10¹⁵ operações por segundo; processadores RISC (PowerPC, ARM) têm conjunto reduzido/otimizado de instruções e programas mais extensos que CISC (Intel, AMD).",
            "teraFLOPS equivale a 10⁶ e petaFLOPS a 10⁹; processadores CISC nunca aceitam mais de 5 instruções distintas.",
            "MIPS mede operações de ponto flutuante e é considerada pelos slides mais moderna que FLOPS.",
            "RISC gera programas menores do que CISC porque armazena dezenas de instruções redundantes em hardware.",
            "ARM e PowerPC são famílias exclusivas de arquitetura CISC usadas em placas-mãe de 1974."
        ],
        "correct": 0,
        "explanations": [
            "CERTA: Confere exatamente com a tabela de potências do Slide 36 e com os Slides 33–34 (RISC vs. CISC).",
            "ERRADA: 10⁶ é megaFLOPS e 10⁹ é gigaFLOPS; e é o CISC quem possui conjunto AMPLO com redundância.",
            "ERRADA: MIPS mede instruções por segundo; o Slide 35 destaca que FLOPS é mais moderna e significativa.",
            "ERRADA: Pelo Slide 33, programas RISC são MAIS EXTENSOS; programas CISC são MENORES (Slide 34).",
            "ERRADA: PowerPC e ARM são os dois exemplos oficiais de RISC citados no Slide 33."
        ]
    },
    {
        "id": "db-43",
        "module": "7. Software & Org. Computadores",
        "moduleId": "mod7",
        "slideRef": "FC 2 / Aula 11 — Slide 37 (Microprocessador, Microcomputador e Microcontrolador)",
        "stem": "Qual alternativa diferencia CORRETAMENTE Microprocessador, Microcomputador e Microcontrolador segundo o último slide da Aula 11?",
        "options": [
            "Microprocessador = computador completo com monitor; Microcomputador = apenas o chip sem placa; Microcontrolador = cabo serial externo.",
            "Microprocessador = processador inteiro num único chip; Microcomputador = computador cuja CPU é um microprocessador; Microcontrolador = microprocessador + conversores AD e portas seriais/paralelas integrados para hardware embarcado.",
            "Microprocessador e Microcontrolador são exatamente iguais, diferindo apenas pelo idioma inglês/português.",
            "Microcontrolador não possui CPU interna, contendo apenas memória Flash para câmera digital.",
            "Microcomputador é exclusivo de sistemas embarcados sem teclado nem tela."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Inverteu Microprocessador com Microcomputador.",
            "CERTA: Reproduz exatamente as três definições do Slide 37/37.",
            "ERRADA: O Microcontrolador agrega no mesmo chip outros elementos integrados (conversores AD, portas seriais e paralelas).",
            "ERRADA: O Microcontrolador É um microprocessador com periféricos integrados no chip.",
            "ERRADA: Quem é voltado para hardware embarcado e sistemas portáteis de coleta é o Microcontrolador."
        ]
    },
    # --- Módulo 8: Redes de Computadores e Internet (db-44 a db-50) ---
    {
        "id": "db-44",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slides 3–4 (Elementos da Comunicação & Origem do OSI)",
        "stem": "Quais são os 5 componentes essenciais representados no diagrama 'Elementos da Comunicação' e qual é a relação histórica entre o Modelo OSI e o TCP/IP?",
        "options": [
            "CPU, RAM, ROM, ULA e UC; o Modelo OSI foi criado em 2007 pela Microsoft para substituir a Internet.",
            "Emissor, Receptor, Mensagem, Meio Físico e Protocolo; o Modelo OSI (ISO, 1977, 7 camadas) veio depois da realidade, tornando o TCP/IP o padrão de fato.",
            "Barramento, Estrela, Anel, Malha e Repetidor; o Modelo OSI tem 3 camadas e domina todos os roteadores comerciais.",
            "Simplex, Half-duplex, Full-duplex, LAN e WAN; não existe relação histórica entre OSI e TCP/IP.",
            "Compilador, Montador, Interpretador, Protocolo e Fibra; o modelo TCP/IP tem 7 camadas e foi criado em 1977 pela ISO."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: CPU/RAM/ROM/ULA/UC pertencem à arquitetura interna do computador (von Neumann), não aos elementos de comunicação.",
            "CERTA: Combina exatamente os diagramas e notas dos Slides 3 e 4 da Aula 12.",
            "ERRADA: Barramento, Estrela, Anel e Malha são topologias (Slide 7), e o OSI tem 7 camadas.",
            "ERRADA: Os três primeiros são modos de transmissão e os dois últimos são classificações por tamanho.",
            "ERRADA: Quem foi criado em 1977 pela ISO com 7 camadas foi o Modelo OSI."
        ]
    },
    {
        "id": "db-45",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slide 5 (Camadas do Modelo OSI)",
        "stem": "No Modelo OSI (7 camadas), se uma aplicação precisa garantir **criptografia/tradução de caracteres**, **autenticação de conexão** e **aspectos mecânicos/elétricos no cabo**, quais camadas respectivamente cuidam de cada tarefa?",
        "options": [
            "Física (1), Rede (3) e Transporte (4).",
            "Aplicação (7), Enlace (2) e Rede (3).",
            "Apresentação (6), Sessão (5) e Física (1).",
            "Sessão (5), Apresentação (6) e Enlace (2).",
            "Transporte (4), Física (1) e Apresentação (6)."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Física não faz criptografia, e Transporte trata de QoS/sequenciamento.",
            "ERRADA: Aplicação é o software final (browser/ERP) e Enlace faz controle de fluxo/erros.",
            "CERTA: Criptografia/compressão/tradução = Apresentação; conexão/autenticação = Sessão; aspectos mecânicos e elétricos (Ethernet) = Física (Slide 5).",
            "ERRADA: Trocou Sessão com Apresentação e colocou Enlace no lugar da camada Física.",
            "ERRADA: Ordem e atribuições incorretas frente à tabela do Slide 5."
        ]
    },
    {
        "id": "db-46",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slides 5–6 (Mapeamento OSI ↔ TCP/IP)",
        "stem": "No diagrama do Modelo TCP/IP apresentado no Slide 6 da Aula 12, as três camadas superiores do OSI (Aplicação, Apresentação e Sessão) condensam-se em qual camada, e quais protocolos identificam as camadas Transporte e Internet?",
        "options": [
            "Condensam-se na camada de Enlace; os protocolos identificadores são Ethernet e HTML.",
            "Condensam-se na camada Física; os protocolos identificadores são Wi-Fi e Bluetooth.",
            "Condensam-se na camada de Internet; os protocolos identificadores são MAC e CRC.",
            "Condensam-se na camada de Aplicação; Transporte é associada ao TCP (QoS host-a-host) e Internet ao IP (inter-redes).",
            "Permanecem separadas em 7 camadas distintas idênticas às da ISO."
        ],
        "correct": 3,
        "explanations": [
            "ERRADA: Enlace/Acesso à rede está na base da pilha (controle de fluxo e erros entre máquinas).",
            "ERRADA: Camada Física lida com meio físico e aspectos elétricos/mecânicos.",
            "ERRADA: Internet corresponde à camada de Rede do OSI (IP).",
            "CERTA: Traduz com exatidão os rótulos e funções do diagrama comparativo do Slide 6.",
            "ERRADA: O TCP/IP possui menos camadas ao agrupar Aplicação+Apresentação+Sessão."
        ]
    },
    {
        "id": "db-47",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slide 7 (Topologias Comuns de Rede)",
        "stem": "Ao projetar uma rede corporativa local e um backbone resistente a rompimento de cabos, um analista escolhe ligar todas as estações a um switch central (no escritório) e múltiplos enlaces redundantes entre filiais. Quais duas topologias do Slide 7 ele utilizou?",
        "options": [
            "Anel (no escritório) e Barramento (entre filiais).",
            "Estrela (no escritório, com nó central) e Malha (entre filiais, com caminhos redundantes).",
            "Barramento (nó central) e Simplex (redundância múltipla).",
            "WAN (no escritório) e Half-duplex (entre filiais).",
            "Apenas Barramento em ambos os casos, pois Estrela não permite usar switches."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Anel conecta em circuito fechado vizinho a vizinho, e Barramento usa um único cabo linear compartilhado.",
            "CERTA: Estrela = todos os nós conectados a um concentrador central; Malha = múltiplos caminhos redundantes entre os nós (Slide 7).",
            "ERRADA: Barramento não possui nó central e Simplex é modo de transmissão, não topologia.",
            "ERRADA: WAN é tamanho geográfico e Half-duplex é modo de transmissão.",
            "ERRADA: Pelo contrário, o switch/roteador central é justamente o núcleo típico da topologia Estrela (Slides 7 e 10)."
        ]
    },
    {
        "id": "db-48",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slides 8–10 (Redes Locais — LANs)",
        "stem": "De acordo com o Slide 8 da Aula 12 ('Classificação pelo tamanho — LANs'), quais são os limites de distância e as três taxas padrão Ethernet citadas?",
        "options": [
            "10 km sem repetidor ou 100 km com repetidor; taxas de 1 Mbps, 2 Mbps e 5 Mbps.",
            "Acima de 100 km sem fio; taxas exclusivas de 10 Tbps.",
            "180 m sem usar repetidor ou até 10 km usando repetidores; taxas de 10 Mbps (Ethernet), 100 Mbps (Fast-Ethernet) e 1 Gbps (Gigabit).",
            "10 a 100 km sem repetidores; exemplo típico de TV a cabo metropolitana.",
            "Apenas 10 metros via cabo coaxial, incompatível com servidores ou roteadores Wi-Fi."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Os valores oficiais do Slide 8 são 180 m sem repetidor / até 10 km com repetidores.",
            "ERRADA: Acima de 100 km caracteriza uma WAN (Slide 11).",
            "CERTA: Reproduz literalmente todos os números do Slide 8 sobre LANs.",
            "ERRADA: 10 a 100 km e TV a cabo definem uma MAN (Slide 11).",
            "ERRADA: Os Slides 9–10 ilustram LANs interligando clientes, servidores, tablets e smartphones via roteador Wi-Fi/switch."
        ]
    },
    {
        "id": "db-49",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slide 11 (MAN vs. WAN)",
        "stem": "Uma rede cobre cerca de 45 km ligando bairros de uma cidade (similar à rede de TV a cabo), enquanto outra interconecta redes através de continentes (> 1.500 km, como a Internet). Como são classificadas, respectivamente?",
        "options": [
            "WAN e LAN.",
            "MAN (Metropolitan Area Network, 10 a 100 km) e WAN (Wide Area Network, acima de 100 km).",
            "LAN (180m) e MAN (10 a 100 km).",
            "Ambas são LANs com repetidores em série.",
            "Full-duplex e Half-duplex."
        ],
        "correct": 1,
        "explanations": [
            "ERRADA: Inverteu a escala de alcance.",
            "CERTA: Corresponde exatamente ao Slide 11 da Aula 12 (MAN: 10 a 100 km, ex. TV a cabo; WAN: acima de 100 km, ex. Internet).",
            "ERRADA: 45 km já entra na faixa de MAN (10–100 km), e 1.500 km excede 100 km (WAN).",
            "ERRADA: LAN com repetidor chega até 10 km segundo o Slide 8.",
            "ERRADA: Full-duplex e Half-duplex são modos de transmissão, não classificações por tamanho."
        ]
    },
    {
        "id": "db-50",
        "module": "8. Redes e Internet",
        "moduleId": "mod8",
        "slideRef": "FC 2 / Aula 12 — Slides 13–15 (Simplex vs. Half-duplex vs. Full-duplex)",
        "stem": "Em uma ligação telefônica convencional, duas pessoas conseguem falar e ouvir simultaneamente sem precisar dizer 'câmbio'. Qual modo de transmissão explica esse comportamento e qual seria o modo equivalente de um rádio FM comercial de música?",
        "options": [
            "Telefone = Half-duplex; Rádio FM = Full-duplex.",
            "Telefone = Simplex; Rádio FM = Half-duplex.",
            "Telefone = Full-duplex (duas direções ao mesmo tempo); Rádio FM = Simplex (uma única direção).",
            "Ambos operam em modo Half-duplex porque usam ondas de rádio.",
            "Telefone = Barramento; Rádio FM = Malha."
        ],
        "correct": 2,
        "explanations": [
            "ERRADA: Inverteu os modos: quem é simultâneo é Full-duplex, e transmissão unidirecional (rádio/TV) é Simplex.",
            "ERRADA: Telefone não é unidirecional nem rádio FM permite resposta pelo mesmo canal.",
            "CERTA: Traduz com exatidão os Slides 13 e 15 (Simplex = rádio/TV; Full-duplex = telefone; Half-duplex = rádio amador, um de cada vez).",
            "ERRADA: Half-duplex transmite um de cada vez (ex.: rádio amador, Slide 14).",
            "ERRADA: Barramento e Malha são topologias físicas/lógicas, não modos de transmissão."
        ]
    }
]
