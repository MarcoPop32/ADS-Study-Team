# Dossiê de Rastreabilidade — POO em Java (2º Período ADS–IFAM)

**Ementa oficial:** *Fundamentos do paradigma OO; aplicação dos conceitos OO usando uma linguagem de programação; projeto de soluções computacionais usando POO.*

## Fontes Base Verificadas nos PDFs
- **CAELUM:** `caelum.pdf` (302 páginas) — *Java e Orientação a Objetos (FJ-11)*, Caelum.
- **DEITEL:** `deitel.pdf` (970 páginas) — *Java: Como Programar*, Paul & Harvey Deitel.
- **JAVANOTES:** `javanotes7.pdf` (755 páginas) — *Introduction to Programming Using Java (7ª ed.)*, David J. Eck.

---

## Tabela de Rastreabilidade (Ementa → Módulo → Tópicos → PDF Verificado)

### Frente POO I — Fundamentos do Paradigma (`poo1.json`)

| Módulo | Item da Ementa | Tópicos (`15`) | Referências Verificadas nos PDFs |
|---|---|---|---|
| **01 · `poo-paradigma`** | Fundamentos do paradigma OO e Java básico | `1.1` Paradigmas procedural vs. OO<br>`1.2` JDK, JRE, JVM e bytecode<br>`1.3` Anatomia `class` e `main`<br>`1.4` Primitivos e literais<br>`1.5` Primitivo vs. referência<br>`1.6` Casting e operadores<br>`1.7` `println` e `printf`<br>`1.8` `Scanner` e buffer<br>`1.9` `if/else`, `switch` e escopo<br>`1.10` `while`, `do..while` e `for`<br>`1.11` Arrays 1D e `.length`<br>`1.12` `for-each` e matrizes 2D<br>`1.13` `String` imutável e `.equals`<br>`1.14` Métodos estáticos e sobrecarga<br>`1.15` De `struct` (C/ATP) para `class` | • Caelum Cap. 2 (2.3–2.12, pp. 5-12), Cap. 3 (3.1–3.10, pp. 16-27), Cap. 4 (4.1–4.3, pp. 32-36), Cap. 5 (5.1–5.4, pp. 57-60), Cap. 14 (14.8, pp. 190-192)<br>• Deitel Cap. 1 (1.5, pp. 43-45), Cap. 2 (2.2–2.5, pp. 63-74), Cap. 3 (3.3, p. 99), Cap. 6 (6.2–6.12, pp. 193-211), Cap. 7 (pp. 227-248), Cap. 14 (pp. 506-515)<br>• Javanotes Cap. 1 (1.3 & 1.5, pp. 21, 25), Cap. 2 (2.3–2.5, pp. 49-68), Cap. 4 (4.2–4.3, pp. 151-162) |
| **02 · `poo-classes`** | Abstração, classes, objetos e referências na Heap | `2.1` Classe vs. objeto<br>`2.2` Atributos e defaults<br>`2.3` Métodos e mensagens<br>`2.4` `new` (Stack × Heap)<br>`2.5` Aliasing e `==`<br>`2.6` Referência `this`<br>`2.7` Construtores e `this(...)`<br>`2.8` Membros `static`<br>`2.9` Constantes `final`<br>`2.10` Passagem por valor<br>`2.11` `package` e `import`<br>`2.12` Garbage Collector<br>`2.13` `Object` (`toString`/`equals`/`hashCode`)<br>`2.14` Arrays de referências e NPE<br>`2.15` Wrappers, autoboxing e `enum` | • Caelum Cap. 4 (4.2–4.8, pp. 34-45), Cap. 5 (5.2, p. 59), Cap. 6 (6.4–6.6, pp. 75-80), Cap. 12 (12.1–12.3, pp. 161-165), Cap. 14 (14.3–14.7, pp. 183-189), Cap. 17 (17.3, p. 242)<br>• Deitel Cap. 3 (3.4, pp. 99-100), Cap. 7 (7.9, p. 244), Cap. 8 (8.4–8.14, pp. 287-305)<br>• Javanotes Cap. 5 (5.1–5.3 & 5.6, pp. 203-223, 247) |
| **03 · `poo-encapsulamento`** | Encapsulamento, contratos e modelagem UML | `3.1` Ocultamento de informação<br>`3.2` `private`/`public`/`protected`/pacote<br>`3.3` Getters, setters e invariantes<br>`3.4` Comportamento vs. anêmico<br>`3.5` Cópia defensiva e fábricas<br>`3.6` Diagrama de classes UML<br>`3.7` Dependência<br>`3.8` Associação<br>`3.9` Agregação (◇)<br>`3.10` Composição (◆)<br>`3.11` Multiplicidade<br>`3.12` Coesão e acoplamento<br>`3.13` Composição vs. herança<br>`3.14` Estudo de caso Banco/Empresa<br>`3.15` Armadilhas de referências expostas | • Caelum Cap. 4 (4.9, pp. 46-48), Cap. 6 (6.1–6.5, pp. 66-78), Cap. 10 (10.8, p. 139)<br>• Deitel Cap. 1 (1.5.7 & 1.5.11, pp. 44-45), Cap. 3 (3.2.4 & 3.2.6, pp. 96, 98), Cap. 8 (8.3 & 8.7–8.8, pp. 287, 294-297)<br>• Javanotes Cap. 5 (5.1.3, 5.3.4 & 5.4, pp. 210, 225-226) |

### Frente POO II — Aplicação e Projeto (`poo2.json`)

| Módulo | Item da Ementa | Tópicos (`15`) | Referências Verificadas nos PDFs |
|---|---|---|---|
| **04 · `poo-heranca`** | Herança, classes abstratas e polimorfismo | `4.1` `extends` ("é-um")<br>`4.2` Hierarquia e `Object`<br>`4.3` Construtores e `super(...)`<br>`4.4` Modificador `protected`<br>`4.5` `@Override` vs. sobrecarga<br>`4.6` `super.metodo()` e `final`<br>`4.7` Polimorfismo e upcasting<br>`4.8` Ligação dinâmica<br>`4.9` Folha polimórfica<br>`4.10` Downcasting e `instanceof`<br>`4.11` Classes abstratas<br>`4.12` Métodos abstratos e Template<br>`4.13` Substituição de Liskov (LSP)<br>`4.14` `equals` em hierarquias<br>`4.15` Armadilhas e shadowing | • Caelum Cap. 7 (7.1–7.8, pp. 84-99), Cap. 9 (9.1–9.4, pp. 115-120), Cap. 14 (14.3–14.5, pp. 183-187), Cap. 15 (15.9, p. 209)<br>• Deitel Cap. 9 (9.1–9.4, pp. 319-338), Cap. 10 (10.1–10.5, pp. 347-365)<br>• Javanotes Cap. 5 (5.5–5.6, pp. 236-250) |
| **05 · `poo-interfaces-colecoes`** | Interfaces, exceções e Collections Framework | `5.1` Interfaces e `implements`<br>`5.2` Desacoplamento e `default`<br>`5.3` `Comparable` e `Comparator`<br>`5.4` `Throwable` e call stack<br>`5.5` Checked vs. Unchecked<br>`5.6` `try/catch/finally` e try-with-res<br>`5.7` `throw`, `throws` e exceções próprias<br>`5.8` Collections: `List/Set/Queue/Map`<br>`5.9` `ArrayList` vs. `LinkedList`<br>`5.10` `HashSet`/`TreeSet` + `hashCode`<br>`5.11` `HashMap` / `TreeMap`<br>`5.12` Generics (`<T>`)<br>`5.13` `Iterator` e modificação segura<br>`5.14` Lambdas e interfaces funcionais<br>`5.15` `Stream` (`filter`/`map`/`collect`) | • Caelum Cap. 10 (10.1–10.8, pp. 124-139), Cap. 11 (11.1–11.10, pp. 140-157), Cap. 16 (16.1–16.13, pp. 211-232)<br>• Deitel Cap. 10 (10.9–10.10, pp. 366-375), Cap. 11 (11.3–11.9, pp. 386-400), Cap. 16 (pp. 573-592), Cap. 17 (pp. 607-626), Cap. 20 (pp. 690-705)<br>• Javanotes Cap. 5 (5.7–5.8.4, pp. 251-258), Cap. 8 (8.3, pp. 408-420), Cap. 10 (pp. 493-530) |
| **06 · `poo-projeto`** | Projeto de soluções computacionais OO, SOLID, arquivos e JDBC | `6.1` SRP e camadas<br>`6.2` OCP e LSP<br>`6.3` ISP e DIP<br>`6.4` Singleton e Factory<br>`6.5` Strategy<br>`6.6` Observer e eventos<br>`6.7` Arquitetura MVC<br>`6.8` Swing (`JFrame`/`ActionListener`)<br>`6.9` `java.io` e arquivos texto<br>`6.10` NIO e serialização<br>`6.11` JDBC e ponte com SQL<br>`6.12` `PreparedStatement` e `ResultSet`<br>`6.13` Padrão DAO / Repository<br>`6.14` JAR, `Javadoc` e pacotes<br>`6.15` Projeto integrador Biblioteca OO | • Caelum Cap. 10 (10.4 & 10.8, pp. 133, 139), Cap. 12–13 (pp. 161-179), Cap. 15 (pp. 198-209)<br>• Deitel Cap. 12 (pp. 411-435), Cap. 15 (pp. 542-561), Cap. 24 (JDBC, pp. 848-875)<br>• Javanotes Cap. 6 (GUI/MVC/Events/JAR, pp. 266-334), Cap. 11 (Files/Streams, pp. 545-580) |

---

## Inventário Quantitativo Esperado
- **Tópicos:** `6 × 15 = 90` (`poo-1-1`..`poo-6-15`)
- **MCQs (A–E, 5 explicações):** `6 × 30 = 180`
- **Certo / Errado:** `6 × 10 = 60`
- **Problemas Clássicos:** `6 × 2 = 12`
- **Simulados (2h, 14 questões c/ execução Java client-side):** `6` (`poo-sim-1`..`poo-sim-6`)
- **Cheat Sheet:** `4` painéis (2 em `poo1.json`, 2 em `poo2.json`)
