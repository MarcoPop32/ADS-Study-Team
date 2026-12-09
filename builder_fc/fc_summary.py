"""Fichas expressas da aba Resumo Geral cobrindo TODOS os 8 módulos de Fundamentos da Computação."""
from __future__ import annotations

SUMMARY_MODULES = [
    {
        "id": "sum-1",
        "group": "etica",
        "view": "etica",
        "cardId": "card-m1-1",
        "accent": "#7c3aed",
        "badge": "Módulo 1 • Eixo Humanístico",
        "title": "1. Repercussões Sociais da Computação & Caso Google",
        "bullets": [
            "O avanço da Ciência da Computação obscurece valores tradicionais e gera dilemas inéditos em 5 frentes: Legislação (propriedade intelectual), Ética, Governo (regulação estatal), Filosofia (comportamento inteligente vs. inteligência real) e Sociedade (novas liberdades vs. novos controles).",
            "Frequentemente NÃO existe uma única resposta definitiva — muitas soluções válidas são concessões entre pontos de vista opostos.",
            "Postura profissional esperada: escuta ativa, debate racional, concessões equilibradas e disposição para mudar de opinião.",
            "Estudo de Caso Google Inc. (1998): Buscas (censura/submissão a governos), YouTube (conteúdo de terceiros), Google Books (escopo de propriedade intelectual) e Google Maps (privacidade no Street View)."
        ],
        "tableHeaders": ["Esfera / Serviço", "Questão Central"],
        "tableRows": [
            ["Filosofia / Sociedade", "Comportamento inteligente vs. inteligência real; liberdades vs. controles"],
            ["Motor de Buscas / Maps", "Censura por governos locais (Buscas) e privacidade individual (Maps)"],
            ["YouTube / Google Books", "Responsabilidade por mídia de terceiros e propriedade intelectual"]
        ],
        "examTrap": "Gmail é citado nos slides como exemplo de ESPÍRITO EMPREENDEDOR, não de problema ético; e nos dilemas sociais quase nunca há resposta única absoluta."
    },
    {
        "id": "sum-2",
        "group": "etica",
        "view": "etica",
        "cardId": "card-m2-1",
        "accent": "#7c3aed",
        "badge": "Módulo 2 • Filosofia & Virtudes",
        "title": "2. As 4 Abordagens Éticas, Platão/Aristóteles e 7 Perigos (Gandhi)",
        "bullets": [
            "Consequências (Utilitarismo): 'Quais são as consequências?' — busca bem maior para a maioria, mas falha ao permitir sacrificar/escravizar uma minoria.",
            "Deveres: 'Quais são meus deveres?' — obrigações intrínsecas independente do resultado (rejeita escravidão), mas falha em deveres conflitantes (verdade vs. confiança, guerra defensiva).",
            "Contratos: 'Que contratos tenho?' — evita o estado da natureza (Mad Max), mas falha diante de novas tecnologias ainda sem contrato estabelecido.",
            "Caráter / Virtudes (Platão e Aristóteles): 'Quem eu quero ser?' — boa conduta flui de hábitos virtuosos; brilha em cenários inéditos.",
            "7 Perigos (Gandhi): Riqueza s/ trabalho, Prazer s/ consciência, Conhecimento s/ caráter, Negócios s/ ética, Ciência s/ humanidade, Religião s/ sacrifício, Política s/ princípios."
        ],
        "tableHeaders": ["Abordagem Ética", "Pergunta-Guia e Principal Falha"],
        "tableRows": [
            ["Consequências (Utilitarismo)", "Quais as consequências? | Pode sacrificar/escravizar minoria"],
            ["Deveres / Contratos", "Quais meus deveres? (trava em conflito) | Que contratos tenho? (falha no novo)"],
            ["Caráter (Platão/Aristóteles)", "Quem eu quero ser? | Guia mesmo sem leis/contratos prévios"]
        ],
        "examTrap": "Não confundir a falha dos Contratos (território novo sem contrato) com a dos Deveres (dois deveres em conflito) nem com a das Consequências (sacrifício de minoria)."
    },
    {
        "id": "sum-3",
        "group": "logica",
        "view": "logica",
        "cardId": "card-m3-1",
        "accent": "#2563eb",
        "badge": "Módulo 3 • Representação Digital",
        "title": "3. Bits, Pesos Posicionais, Erros Numéricos e Hexadecimal",
        "bullets": [
            "Bit (0 ou 1) é representado por qualquer dispositivo de 2 estados (interruptor ligado/desligado, relé aberto/fechado).",
            "Base Binária posicional: pesos dobram da direita para a esquerda (2⁰=1, 2¹=2, 2²=4, 2³=8, 2⁴=16, 2⁵=32...). Ex.: 1011₂ = 11; 11001₂ = 25; 101101₂ = 45.",
            "Conversão Decimal → Binário: divisões sucessivas por 2 guardando os restos e lendo do último resto ao primeiro.",
            "Complemento de Dois representa inteiros com sinal; Vírgula Flutuante representa frações/reais. Erros: Overflow (estouro de capacidade) e Truncamento (perda de precisão).",
            "Hexadecimal (base 16: 0–9, A–F) agrupa exatos 4 bits por símbolo, compactando fluxos de bits longos. Ex.: 10110101₂ = B5₁₆."
        ],
        "tableHeaders": ["Representação / Conceito", "Regra Rápida de Consulta"],
        "tableRows": [
            ["Pesos Binários (8 bits)", "128 | 64 | 32 | 16 | 8 | 4 | 2 | 1"],
            ["Complemento de 2 vs. Float", "Inteiros positivos/negativos vs. números com parte fracionária"],
            ["Hexadecimal (4 bits)", "A=10 (1010), B=11 (1011), C=12 (1100), D=13 (1101), E=14 (1110), F=15 (1111)"]
        ],
        "examTrap": "Overflow ocorre ao ultrapassar o limite máximo de bits; Truncamento ocorre ao cortar dígitos menos significativos/fracionários que não cabem."
    },
    {
        "id": "sum-4",
        "group": "logica",
        "view": "logica",
        "cardId": "card-m4-1",
        "accent": "#2563eb",
        "badge": "Módulo 4 • Circuitos & RAM",
        "title": "4. Portas Lógicas (Boole), Circuito Flip-Flop e Células de RAM",
        "bullets": [
            "Álgebra de George Boole: AND (só dá 1 se ambas = 1), OR (dá 1 se ao menos uma = 1), XOR (só dá 1 quando entradas são DIFERENTES), NOT (inversor).",
            "Portas lógicas não precisam ser eletrônicas — podem ser construídas com engrenagens, relés, dispositivos ópticos ou transistores (ex.: chip TTL 7400).",
            "Circuito Flip-Flop (OR + AND + NOT com realimentação): armazena 1 bit em estado de repouso (0, 0) até que um pulso externo altere seu valor.",
            "Memória Principal (RAM): células de 8 bits (1 byte) com endereço numérico único e Acesso Aleatório (qualquer endereço em tempo constante), porém volátil.",
            "Capacidade usa potências binárias de 1024 (2¹⁰): 1 KB = 1.024 B, 1 MB = 2²⁰ B, 1 GB = 2³⁰ B."
        ],
        "tableHeaders": ["Porta / Elemento", "Comportamento-Chave"],
        "tableRows": [
            ["AND / OR / XOR / NOT", "Produto (1∧1=1) | Soma (1∨0=1) | Diferentes (1⊕0=1, 1⊕1=0) | Inverte"],
            ["Flip-Flop", "Armazena 1 bit usando realimentação enquanto entradas = (0, 0)"],
            ["Célula RAM", "8 bits (1 byte), endereçável aleatoriamente, volátil, múltiplos de 2¹⁰ = 1.024"]
        ],
        "examTrap": "Na porta XOR, entradas IGUAIS (1,1 ou 0,0) sempre resultam em 0! E em memória, 1 KB vale 1.024 bytes (2¹⁰), não 1.000."
    },
    {
        "id": "sum-5",
        "group": "hardware",
        "view": "hardware",
        "cardId": "card-m5-1",
        "accent": "#0d9488",
        "badge": "Módulo 5 • Arquitetura Física",
        "title": "5. Hardware, CPU (UC/ULA/Clock), RAM/ROM/Cache, Chipset & Bus",
        "bullets": [
            "Ciclo básico: Entrada → Armazenamento → Processamento → Saída. Periféricos: Entrada (teclado, mouse, scanner), Saída (monitor, impressora, plotter) e Mistos (touchscreen, placa de rede, pendrive, gravador DVD).",
            "Sistema Central = CPU + Memória Principal. CPU tem UC (coordena busca-decodificação-execução), ULA (cálculos e lógica), Registradores (palavra 16/32/64 bits) e Clock (pulso de sincronização em GHz, não relógio de horas).",
            "Memórias: Cache SRAM (~5–7 ns, L1/L2/L3, volátil) > RAM DDR3/DDR4 (volátil, suporta DMA e memória virtual) vs. ROM (não-volátil: BIOS, POST, SETUP e UEFI desde 1998/2007 com mouse e emulação BIOS).",
            "Placa-Mãe & Chipset: Ponte Norte liga CPU às vias rápidas (RAM, AGP/PCIe); Ponte Sul liga periféricos mais lentos (USB, ISA, discos, CMOS/bateria CR2032).",
            "Barramentos: Dados, Endereços e Controle. Slots: ISA → PCI (1993) → AGP (1997) → PCIe / USB. SSD tem 8 vantagens sobre HD (silêncio, velocidade, resistência, menor peso/consumo), mas sofre desgaste finito e custa ≥ 2× por GB."
        ],
        "tableHeaders": ["Subsistema", "Volatilidade & Função"],
        "tableRows": [
            ["UC vs. ULA vs. Clock", "UC comanda/decodifica | ULA calcula | Clock sincroniza ciclos (GHz)"],
            ["Cache SRAM / RAM / ROM", "Voláteis (SRAM ~5–7ns; RAM principal) | ROM (BIOS/POST/SETUP/UEFI) é NÃO-volátil"],
            ["Ponte Norte vs. Sul", "Norte: RAM e vídeo rápido | Sul: USB, discos e CMOS"]
        ],
        "examTrap": "Sistema Central = CPU + Memória Principal (NÃO apenas a CPU!); e o Clock da CPU não marca hora do dia — a bateria CMOS é quem mantém data/hora e SETUP."
    },
    {
        "id": "sum-6",
        "group": "massa",
        "view": "massa",
        "cardId": "card-m6-1",
        "accent": "#d97706",
        "badge": "Módulo 6 • Persistência Física",
        "title": "6. Armazenamento em Massa: Magnéticos (HD), Ópticos e Flash/SD",
        "bullets": [
            "Memórias de massa superam a RAM por 4 fatores: não-volatilidade, grande capacidade, menor custo/bit e removibilidade para arquivamento. Desvantagem tradicional: movimento mecânico (ms) muito mais lento que RAM eletrônica (ns).",
            "On-line significa conectado e disponível à máquina sem intervenção humana (não 'ligado à Internet'); Off-line está desconectado/guardado.",
            "HD Magnético: pilha de pratos, cabeças movendo-se EM UNÍSSONO, Trilha (círculo), Cilindro (conjunto vertical de trilhas acessíveis a cada posicionamento) e Setor (arcos contendo o MESMO nº de bits, 512B–KB).",
            "Flash / Pen Drive / SSD: armazena elétrons em compartimentos de dióxido de silício (SiO₂) por anos. Leitura pode ser de 1 byte, mas o apagamento exige apagar BLOCOS inteiros, causando desgaste gradual (por isso não substitui a RAM).",
            "Discos ópticos (CD/DVD/Blu-Ray) são mais confiáveis para arquivamento de longo prazo que Flash. Família SD: SD (≤ 2 GB), SDHC (≤ 32 GB), SDXC (> 1 TB até 2 TB)."
        ],
        "tableHeaders": ["Conceito / Mídia", "Regra Exata dos Slides"],
        "tableRows": [
            ["On-line vs. Off-line", "Acoplado/acessível sem intervenção humana vs. desconectado do sistema"],
            ["Setores do HD", "TODOS os setores contêm o mesmo nº de bits (512B a poucos KB)"],
            ["Flash (SiO₂) & SD", "Lê 1 byte, apaga em bloco (desgaste) | SD ≤2GB, SDHC ≤32GB, SDXC até 2TB"]
        ],
        "examTrap": "NUNCA diga que setores externos do HD guardam mais bits que internos — os slides cravam que TODOS os setores têm o mesmo número de bits! E na Flash, ler não desgasta; apagar blocos repetidamente sim."
    },
    {
        "id": "sum-7",
        "group": "fc2",
        "view": "fc2",
        "cardId": "card-m7-1",
        "accent": "#059669",
        "badge": "Módulo 7 • FC 2 (Aula 11)",
        "title": "7. Software, SO, Tradutores, Utilitários, von Neumann & CPUs",
        "bullets": [
            "Classificação de Software: Básico (SO + Tradutores: Interpretador, Compilador, Montador), Utilitários (ferramentas de disco, antivírus, compressão por repetições, hibernação, backup Completo vs. Incremental) e Aplicativos (Uso Geral vs. Uso Específico; Desktop e Mobile).",
            "SO gerencia processos, RAM, arquivos e E/S: Mono vs. Multi-usuário (Time-sharing em GHz), Mono vs. Multitarefa; GUI usa ícones, mouse, menus cortina e janelas.",
            "Linguagens têm vocabulário + gramática, Sintaxe (forma) e Semântica (significado): Máquina (0/1) → Baixo nível (Assembly `mov ax,[14]`, C/C++/C#/Pascal) → Alto nível (Java, Python, SQL, PHP, JS, Kotlin).",
            "Tabela dos Tradutores (Slide 19): Interpretador (1 instrução, sem saída, erro na hora, desempenho menor) vs. Compilador (todas, Fonte→Objeto `.class`, desempenho melhor, depende do Montador) vs. Montador (todas, Objeto→Executável `.jar`, desempenho melhor, depende do Compilador).",
            "Organização de Computadores: Arquitetura de von Neumann (CPU [ULA+UC], RAM, ROM, Controlador + 3 Barramentos); RISC (PowerPC/ARM, instruções reduzidas, programas mais extensos) vs. CISC (Intel/AMD, instruções amplas, programas menores); IPS/FLOPS (kilo 10³ a peta 10¹⁵); Microcontrolador embute conversores AD + portas para hardware embarcado."
        ],
        "tableHeaders": ["Tópico-Chave de FC 2", "Comparação Rápida"],
        "tableRows": [
            ["Interpretador vs. Compilador vs. Montador", "1 instr. sem saída (menor desemp.) | Fonte→Objeto | Objeto→Executável (melhor desemp.)"],
            ["RISC vs. CISC", "ARM/PowerPC (poucas instr., prog. maiores) vs. Intel/AMD (muitas instr., prog. menores)"],
            ["Microprocessador vs. Microcontrolador", "CPU em 1 chip vs. CPU + conversores AD + portas seriais/paralelas (embarcado)"]
        ],
        "examTrap": "RISC gera programas MAIS EXTENSOS (precisa de mais instruções simples combinadas), enquanto CISC gera programas MENORES! E Backup Incremental copia apenas arquivos modificados."
    },
    {
        "id": "sum-8",
        "group": "fc2",
        "view": "fc2",
        "cardId": "card-m8-1",
        "accent": "#059669",
        "badge": "Módulo 8 • FC 2 (Aula 12)",
        "title": "8. Redes de Computadores, OSI, TCP/IP, Topologias & Transmissão",
        "bullets": [
            "5 Elementos da Comunicação: Emissor, Receptor, Mensagem, Meio Físico e Protocolo.",
            "Modelo OSI (ISO, 1977): 7 camadas (7-Aplicação, 6-Apresentação [criptografia/compressão], 5-Sessão, 4-Transporte [QoS], 3-Rede [IP/roteamento], 2-Enlace [fluxo/correção de erros], 1-Física [Ethernet] + Meio Físico). Veio depois da realidade; TCP/IP é o padrão de fato!",
            "Modelo TCP/IP (Slide 6): Aplicação (equivale 7+6+5 do OSI), Transporte/TCP, Internet/IP (equivale Rede), Acesso à Rede (equivale Enlace) e Física.",
            "4 Topologias Comuns: Barramento, Estrela, Anel e Malha. Alcance: LAN (180m sem repetidor ou até 10km com repetidores; 10M Ethernet, 100M Fast, 1G Gigabit), MAN (10–100 km, TV a cabo), WAN (> 100 km, Internet).",
            "3 Modos de Transmissão: Simplex (1 direção: rádio/TV), Half-duplex (2 direções, um de cada vez: rádio amador) e Full-duplex (2 direções ao mesmo tempo: telefone)."
        ],
        "tableHeaders": ["Classificação / Modo", "Números & Exemplos dos Slides"],
        "tableRows": [
            ["LAN / MAN / WAN", "LAN: 180m–10km (10M/100M/1G) | MAN: 10–100km (TV a cabo) | WAN: >100km (Internet)"],
            ["OSI (1977) vs. TCP/IP", "OSI = 7 camadas teóricas | TCP/IP = padrão de fato (Internet/IP = Rede; Acesso = Enlace)"],
            ["Simplex / Half / Full-duplex", "1 direção (Rádio/TV) | 2 direções alternadas (Rádio amador) | 2 simultâneas (Telefone)"]
        ],
        "examTrap": "O Modelo OSI NÃO é o padrão usado na prática — o TCP/IP é o padrão DE FATO! E em Modos de Transmissão, Half-duplex vai nos dois sentidos, mas UM DE CADA VEZ (como rádio amador)."
    }
]
