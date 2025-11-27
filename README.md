# Projeto individual 1 OP-3
### Aluno: Gabriel Gallo Menequini Coutinho 

## Introdução
O projeto apresentado neste repositório é um jogo de quebra de senha onde um jogador utiliza da parte física (potênciometro e botão) para criar uma senha de até 7 valores a qual o segundo jogador terá 30s para descobrí-la.

## Dependências
Para conseguir jogá-lo, é necessário contruir o sistema físico e instalar as dependências para executar o código

### Sistema físico
![fisico](/img/fisico.jpg)

A imagem acima representa o sistema físico (exceto o Raspberry Pi Pico utilizado para processamento) o qual utiliza-se o potênciometro (conectado no GP28 para leitura analógica) para fazer o input do valor (0-100) e o botão para confirmar o envio do valor (conectado no GP16).
Para adicionar o código no Raspberry Pi Pico, basta conectá-lo ao computador, abrir alguma IDE que consiga utilizá-lo como interpretador (ex: Thonny) e salvar o código 'micro.py' como 'main.py' no controlador. Após isso desconecte-o do computador e conecte-o novamente que o código estará executando e mandando serialmente as informações.

### Sistema digital
Para conseguir executar o programa no computador, é necessário ter o python instalado na máquina e instalar as bibliotecas 'pyserial' e 'pygame' (`pip install _biblioteca_`), além de verificar em qual port está conectado o Raspberry Pi Pico e mudar no código caso seja diferente do COM7.
Por fim, abra um CLI na pasta correspondente e execute o código 'pc.py'.

## Como jogar
O jogo consiste em dois jogadores: um para criar a senha e um para adivinhar a senha criada. O criador da senha inicia usando o sistema físico para criar o código com até 7 valores e, após a adição destes valores, o segundo jogador será enviado para uma outra tela onde ele terá 30 segundos para adivinhar os valores colocados em ordem para ganhar o jogo.
Para ajudar o segundo jogador, a tela registra o valor colocado, os valores descobertos, quanto tempo falta e muda a cor do fundo com base no quão próximo o valor colocado está do valor presente na senha. Desta maneira, o primeiro jogador ganha caso o segundo jogador não consiga adivinhar a senha em 30s e o segundo jogador ganha caso ele consiga adivinhar.