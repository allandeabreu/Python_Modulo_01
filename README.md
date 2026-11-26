# 🌱 python_modulo_01

Módulo 01 de Python, focado em **Programação Orientada a Objetos (POO)**.
Ao longo de 7 exercícios, construímos um jardim virtual: começamos com uma
classe simples e evoluímos até herança, encapsulamento e classes aninhadas.

## 📚 Conceitos praticados

- Classes, objetos e o método `__init__`
- Métodos de instância
- Type hints (`str`, `int`, `float`, `None`)
- Encapsulamento (atributos protegidos com `_`, getters e setters)
- Validação de dados
- Herança e `super()`
- Sobrescrita de métodos (*override*)
- `@staticmethod` e `@classmethod`
- Classes aninhadas (*nested classes*)
- Boa prática `if __name__ == "__main__":`

## 📁 Estrutura do projeto

```
python_modulo_01/
├── ft_garden_intro.py
├── ft_garden_data.py
├── ft_plant_growth.py
├── ft_plant_factory.py
├── ft_garden_security.py
├── ft_plant_types.py
└── ft_garden_analytics.py
```

## 🚀 Como executar

**Requisitos:** Python 3.10 ou superior.

```bash
# Clone o repositório
git clone https://github.com/SEU_USUARIO/python_modulo_01.git
cd python_modulo_01

# Execute qualquer exercício
python3 ft_garden_intro.py
```

## 📝 Exercícios

### 00 · `ft_garden_intro.py`
Introdução às classes. Define a classe `Plant` com `name`, `height` e `age`,
cria um objeto e exibe suas informações.

### 01 · `ft_garden_data.py`
Adiciona o método `show()` à classe `Plant` e cria um pequeno registro de
várias plantas (Rose, Sunflower, Cactus).

### 02 · `ft_plant_growth.py`
Simula o crescimento de uma planta durante uma semana com os métodos `grow()`
e `age()`, e mostra o quanto ela cresceu no total.

### 03 · `ft_plant_factory.py`
Uma "fábrica" que cria várias plantas (Rose, Oak, Cactus, Sunflower, Fern)
com diferentes alturas e idades.

### 04 · `ft_garden_security.py`
Encapsulamento: `_height` e `_age` ficam protegidos e só podem ser alterados
por `set_height()` e `set_age()`, que rejeitam valores negativos.

### 05 · `ft_plant_types.py`
Herança: a classe base `Plant` é estendida por três subclasses.

| Classe      | Atributos extras                         | Comportamento especial          |
|-------------|------------------------------------------|---------------------------------|
| `Flower`    | `color`, `has_bloomed`                   | `bloom()`                       |
| `Tree`      | `trunk_diameter`                         | `produce_shade()`               |
| `Vegetable` | `harvest_season`, `nutritional_value`    | valor nutricional cresce com o tempo |

### 06 · `ft_garden_analytics.py`
Recursos avançados de classe: método estático (`check_years_old`), método de
classe (`without_name`) e classe aninhada `Stats`, que registra quantas vezes
`grow`, `age` e `show` foram chamados. Inclui também a subclasse `Seed` e uma
`Stats` especializada em `Tree`, que conta chamadas de `produce_shade`.

## 🖥️ Exemplo de saída

```text
$ python3 ft_garden_data.py
=== Garden Plant Registry ===
Rose: 25cm, 30 days old
Sunflower: 80cm, 45 days old
Cactus: 15cm, 120 days old
```

## 👤 Autor

Feito por **SEU_NOME** ([@SEU_USUARIO](https://github.com/SEU_USUARIO)).
