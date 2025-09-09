# Chess Game in Terminal

Um jogo de xadrez completo e interativo que roda inteiramente no terminal, com interface visual estilizada e modos de jogo para diferentes níveis de habilidade.

## Funcionalidades

- **Jogo contra IA**: Desafie uma inteligência artificial que faz movimentos válidos aleatórios.
- **Dois Modos de Jogo**:
  - **Modo Pro**: Jogabilidade tradicional, sem auxílios visuais.
  - **Modo Noob**: Auxílio visual com destaques verdes ("O") para movimentos válidos da peça selecionada.
- **Interface Visual**:
  - Tabuleiro renderizado com bordas e separadores.
  - Peças representadas por abreviações (W-P para Peão Branco, B-Q para Rainha Preta, etc.).
  - Perspectiva ajustada automaticamente baseada na cor do jogador (branco embaixo para brancos, preto embaixo para pretos).
  - Coordenadas Y (linhas) no lado direito do tabuleiro.
- **Histórico de Jogadas**: Exibe as últimas 10 jogadas ao lado direito.
- **Salvar Histórico**: Opção de salvar todas as jogadas em um arquivo `chess_history.txt`.
- **Validação Completa**: Regras de movimento para todas as peças, incluindo captura, obstáculos e movimentos especiais (como avanço duplo do peão).
- **Sorteio de Cor**: A cor do jogador (branco ou preto) é sorteada no início.

## Peças e Abreviações

- **Peão**: W-P / B-P
- **Torre**: W-R / B-R
- **Cavalo**: W-N / B-N
- **Bispo**: W-B / B-B
- **Rainha**: W-Q / B-Q
- **Rei**: W-K / B-K

## Como Jogar

1. **Instalação**: Certifique-se de ter Python 3 instalado.
2. **Execução**: Rode `python chess.py` no terminal.
3. **Seleção de Modo**:
   - Digite `1` para Modo Pro.
   - Digite `2` para Modo Noob.
4. **Jogo**:
   - A cor do jogador é sorteada (branco ou preto).
   - Digite a posição inicial (ex: `e2`).
   - No Modo Noob: Confirme a peça e veja os movimentos válidos destacados em verde.
   - Digite a posição final (ex: `e4`).
   - O tabuleiro atualiza automaticamente.
   - Pressione Enter para o movimento da IA.
5. **Comandos Especiais**:
   - Digite `quit` para sair.
   - No final, escolha salvar o histórico (`y/n`).

## Requisitos

- Python 3.x
- Terminal que suporte códigos ANSI (para destaques verdes no Modo Noob).

## Estrutura do Código

- `chess.py`: Arquivo principal contendo todas as classes e lógica do jogo.
- Classes principais:
  - `Piece`: Classe base para peças.
  - `Pawn`, `Rook`, `Knight`, `Bishop`, `Queen`, `King`: Implementações específicas.
  - `Board`: Gerencia o tabuleiro, movimentos e exibição.
- Funções principais:
  - `main()`: Loop principal do jogo.
  - `ai_move()`: Lógica da IA.

## Exemplo de Jogo

```
    ┌───┬───┬───┬───┬───┬───┬───┬───┐
   │ B-R│ B-N│ B-B│ B-Q│ B-K│ B-B│ B-N│ B-R│ 8
   ├───┼───┼───┼───┼───┼───┼───┼───┤
   │ B-P│ B-P│ B-P│ B-P│ B-P│ B-P│ B-P│ B-P│ 7
   ├───┼───┼───┼───┼───┼───┼───┼───┤
   │ . │   │ . │   │ . │   │ . │   │ 6
   ├───┼───┼───┼───┼───┼───┼───┼───┤
   │   │ . │   │ . │   │ . │   │ . │ 5
   ├───┼───┼───┼───┼───┼───┼───┼───┤
   │ . │   │ . │   │ . │   │ . │   │ 4
   ├───┼───┼───┼───┼───┼───┼───┼───┤
   │   │ . │   │ . │   │ . │   │ . │ 3
   ├───┼───┼───┼───┼───┼───┼───┼───┤
   │ W-P│ W-P│ W-P│ W-P│ W-P│ W-P│ W-P│ W-P│ 2
   └───┴───┴───┴───┴───┴───┴───┴───┘
    a   b   c   d   e   f   g   h
```

## Contribuição

Sinta-se à vontade para contribuir com melhorias, como:
- Implementação de xeque e xeque-mate.
- IA mais avançada (minimax, etc.).
- Suporte a mais idiomas.
- Melhorias na interface.

## Licença

Este projeto é de código aberto e está sob a licença MIT. Use e modifique como quiser!

## Autor

Criado por [Seu Nome]. Divirta-se jogando!
