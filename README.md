# **`axiom`**

A fast, lightweight, and developer-friendly **Mathematical Utility API** built with `FastAPI`.
Covers mathematical domains with 60+ endpoints and a consistent, predictable response structure.

## 🧮 **Features**

- 60+ endpoints across 7 mathematical domains
- Consistent `JSON` response structure across all endpoints
- Input validation — invalid inputs return `None` safely, never crash
- Step by step explanations on complex calculations
- `health` check, `ping`, and `test` endpoints with full system info
- Auto-generated API docs via `Swagger UI` and `ReDoc`

---

## 🗂️ **Domains**

| Domain         | What it covers                                                                     |
| -------------- | ---------------------------------------------------------------------------------- |
| **Numbers**    | Primes, Fibonacci, Armstrong, Perfect, GCD, LCM, Palindrome, Harshad, Abundant     |
| **Sequences**  | Arithmetic, Geometric, Square, Cube, Triangular, Catalan, Lucas, Collatz           |
| **Statistics** | Mean, Median, Mode, Range, Variance, Standard Deviation, Summary                   |
| **Geometry**   | Area and perimeter of all 2D shapes, volume and surface area of all 3D shapes      |
| **Convert**    | Binary, Hex, Octal, Roman numerals, Degrees, Radians                               |
| **Fun**        | Magic square, FizzBuzz, Pi digits, Euler digits, Happy numbers, Kaprekar, Goldbach |
| **Health**     | Server health, system info, ping, response structure reference                     |

---

## 🛠️ **Tech Stack**

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="60" /><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" width="60" /><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" width="60"/><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" width="60" /><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bash/bash-original.svg" width="60" />

---

## 🖥️ **Installation**

```bash
# clone the repo
git clone https://github.com/manakcodes/axiom.git

# navigate into the project
cd axiom

# create virtual environment
python3 -m venv .venv

# activate — macOS / Linux
source .venv/bin/activate

# activate — Windows
.venv\Scripts\activate

# install dependencies via pip
pip install -r requirements.txt

# OR install via uv
uv add -r requirements.txt

# run the server
uvicorn axiom.main:app --reload --port 8000
```

---

## 📡 **API Endpoints**

### Numbers `/numbers`

| Method | Endpoint                                 | Description                      |
| ------ | ---------------------------------------- | -------------------------------- |
| `GET`  | `/numbers/prime/check?n=17`              | Is 17 prime                      |
| `GET`  | `/numbers/prime/generate?limit=100`      | All primes up to 100             |
| `GET`  | `/numbers/prime/nth?n=10`                | 10th prime number                |
| `GET`  | `/numbers/prime/next?n=14`               | Next prime after 14              |
| `GET`  | `/numbers/prime/factors?n=360`           | Prime factorization of 360       |
| `GET`  | `/numbers/fibonacci/nth?n=10`            | 10th Fibonacci number            |
| `GET`  | `/numbers/fibonacci/series?n=10`         | First 10 Fibonacci numbers       |
| `GET`  | `/numbers/fibonacci/check?n=144`         | Is 144 a Fibonacci number        |
| `GET`  | `/numbers/factorial?n=10`                | 10! = 3628800                    |
| `GET`  | `/numbers/gcd?a=48&b=18`                 | GCD of 48 and 18                 |
| `GET`  | `/numbers/lcm?a=12&b=18`                 | LCM of 12 and 18                 |
| `GET`  | `/numbers/armstrong/check?n=153`         | Is 153 an Armstrong number       |
| `GET`  | `/numbers/armstrong/generate?limit=1000` | All Armstrong numbers up to 1000 |
| `GET`  | `/numbers/perfect/check?n=28`            | Is 28 a perfect number           |
| `GET`  | `/numbers/perfect/generate?limit=1000`   | All perfect numbers up to 1000   |
| `GET`  | `/numbers/palindrome/check?n=121`        | Is 121 a palindrome number       |
| `GET`  | `/numbers/abundant/check?n=12`           | Is 12 an abundant number         |
| `GET`  | `/numbers/harshad/check?n=18`            | Is 18 a Harshad number           |

### Sequences `/sequences`

| Method | Endpoint                                        | Description                   |
| ------ | ----------------------------------------------- | ----------------------------- |
| `GET`  | `/sequences/arithmetic?start=2&diff=3&terms=10` | 2, 5, 8, 11...                |
| `GET`  | `/sequences/geometric?start=2&ratio=3&terms=10` | 2, 6, 18, 54...               |
| `GET`  | `/sequences/square?n=10`                        | First 10 square numbers       |
| `GET`  | `/sequences/cube?n=10`                          | First 10 cube numbers         |
| `GET`  | `/sequences/triangular?n=10`                    | First 10 triangular numbers   |
| `GET`  | `/sequences/catalan?n=10`                       | First 10 Catalan numbers      |
| `GET`  | `/sequences/lucas?n=10`                         | First 10 Lucas numbers        |
| `GET`  | `/sequences/collatz?n=27`                       | Full Collatz sequence from 27 |
| `GET`  | `/sequences/collatz/steps?n=27`                 | Steps to reach 1 from 27      |

### Statistics `/statistics`

| Method | Endpoint                           | Description                  |
| ------ | ---------------------------------- | ---------------------------- |
| `POST` | `/statistics/mean/`                | Mean of a dataset            |
| `POST` | `/statistics/median/`              | Median of a dataset          |
| `POST` | `/statistics/mode/`                | Mode of a dataset            |
| `POST` | `/statistics/range/`               | Range of a dataset           |
| `POST` | `/statistics/variance/`            | Variance of a dataset        |
| `POST` | `/statistics/standard_deviation/`  | Standard deviation           |
| `POST` | `/statistics/statistical_summary/` | All of the above in one shot |

### Probability `/probability`

| Method | Endpoint                               | Description                  |
| ------ | -------------------------------------- | ---------------------------- |
| `GET`  | `/probability/coin/flip`               | Heads or tails               |
| `GET`  | `/probability/coin/flip?n=10`          | Flip N times                 |
| `GET`  | `/probability/dice/roll?sides=6`       | Roll a dice                  |
| `GET`  | `/probability/dice/roll?sides=6&n=5`   | Roll N dice                  |
| `GET`  | `/probability/dice/roll?notation=3d6`  | DnD notation roll            |
| `GET`  | `/probability/cards/draw?n=5`          | Draw N cards                 |
| `GET`  | `/probability/cards/draw/poker`        | Draw a poker hand            |
| `GET`  | `/probability/lottery?range=49&pick=6` | Pick 6 from 49               |
| `GET`  | `/probability/birthday?people=23`      | Birthday paradox probability |
| `GET`  | `/probability/combinations?n=10&r=3`   | nCr                          |
| `GET`  | `/probability/permutations?n=10&r=3`   | nPr                          |

### Convert `/convert`

| Method | Endpoint                                | Description        |
| ------ | --------------------------------------- | ------------------ |
| `GET`  | `/convert/decimal/to-binary?n=255`      | 255 → 11111111     |
| `GET`  | `/convert/decimal/to-hex?n=255`         | 255 → FF           |
| `GET`  | `/convert/decimal/to-octal?n=255`       | 255 → 377          |
| `GET`  | `/convert/binary/to-decimal?n=11111111` | 11111111 → 255     |
| `GET`  | `/convert/hex/to-decimal?n=FF`          | FF → 255           |
| `GET`  | `/convert/octal/to-decimal?n=377`       | 377 → 255          |
| `GET`  | `/convert/roman?n=2026`                 | 2026 → MMXXVI      |
| `GET`  | `/convert/roman/decode?r=MMXXVI`        | MMXXVI → 2026      |
| `GET`  | `/convert/degrees/to-radians?d=180`     | 180° → 3.14159 rad |
| `GET`  | `/convert/radians/to-degrees?r=3.14159` | 3.14159 rad → 180° |

### Fun `/fun`

| Method | Endpoint                              | Description                      |
| ------ | ------------------------------------- | -------------------------------- |
| `GET`  | `/fun/magic-square?n=3`               | Generate 3×3 magic square        |
| `GET`  | `/fun/fizzbuzz?limit=100`             | Classic FizzBuzz up to 100       |
| `GET`  | `/fun/fizzbuzz/custom`                | Custom words and divisors        |
| `GET`  | `/fun/pi/digits?n=100`                | First 100 digits of π            |
| `GET`  | `/fun/e/digits?n=100`                 | First 100 digits of e            |
| `GET`  | `/fun/happy/check?n=19`               | Is 19 a happy number             |
| `GET`  | `/fun/happy/generate?limit=100`       | All happy numbers up to 100      |
| `GET`  | `/fun/automorphic/check?n=76`         | Is 76 automorphic                |
| `GET`  | `/fun/kaprekar/check?n=6174`          | Is 6174 a Kaprekar number        |
| `GET`  | `/fun/kaprekar/routine?n=1234`        | Run Kaprekar routine             |
| `GET`  | `/fun/narcissistic/generate?digits=3` | All 3-digit narcissistic numbers |
| `GET`  | `/fun/goldbachs?n=28`                 | Express 28 as sum of two primes  |

### Health `/health`

| Method | Endpoint         | Description                            |
| ------ | ---------------- | -------------------------------------- |
| `GET`  | `/health`        | Full index — all routers and links     |
| `GET`  | `/health/status` | Server health and system info          |
| `GET`  | `/health/test`   | Success and failure response reference |
| `GET`  | `/health/ping`   | Lightweight alive check                |

---

## 🦺 **API Usage**

Every endpoint returns the same predictable response shape — always.

**SUCCESS RESPONSE**

```json
{
  "data": [
    {
      "number": 17,
      "is_prime": true
    }
  ],
  "status": "SUCCESS",
  "code": 200,
  "error_message": null,
  "message": "PRIME CHECK FOR 17",
  "execution_time": 1709123456.789
}
```

**FAILURE RESPONSE**

```json
{
  "data": [null],
  "status": "FAILURE",
  "code": 400,
  "error_message": "INVALID INPUT",
  "message": "n MUST BE A POSITIVE INTEGER",
  "execution_time": 1709123456.789
}
```

> `data` is always a list. `error_message` is always `null` on success. `data` is always `[null]` on failure.
> Hit `/health/test` to see live examples of both response structures.

---

## 📑 **API Docs**

Once the server is running, visit:

| Page               | URL                                 |
| ------------------ | ----------------------------------- |
| Index              | http://localhost:8000/health        |
| Swagger UI         | http://localhost:8000/docs          |
| ReDoc              | http://localhost:8000/redoc         |
| Health             | http://localhost:8000/health/status |
| Ping               | http://localhost:8000/health/ping   |
| Response Reference | http://localhost:8000/health/test   |

---

## 🪾 **Project Structure**

```
.
├── axiom
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-314.pyc
│   │   └── main.cpython-314.pyc
│   ├── LICENSE
│   ├── main.py
│   ├── pyproject.toml
│   ├── README.md
│   ├── requirements.txt
│   ├── routers
│   │   ├── __init__.py
│   │   ├── __pycache__
│   │   │   ├── __init__.cpython-314.pyc
│   │   │   ├── convert.cpython-314.pyc
│   │   │   ├── fun_math.cpython-314.pyc
│   │   │   ├── geometry.cpython-314.pyc
│   │   │   ├── health.cpython-314.pyc
│   │   │   ├── numbers.cpython-314.pyc
│   │   │   ├── probability.cpython-314.pyc
│   │   │   ├── sequences.cpython-314.pyc
│   │   │   ├── statistics.cpython-314.pyc
│   │   │   └── test.cpython-314.pyc
│   │   ├── convert.py
│   │   ├── fun_math.py
│   │   ├── geometry.py
│   │   ├── health.py
│   │   ├── numbers.py
│   │   ├── sequences.py
│   │   ├── statistics.py
│   │   └── test.py
│   ├── schema
│   │   ├── __init__.py
│   │   ├── __pycache__
│   │   │   ├── __init__.cpython-314.pyc
│   │   │   └── api_response.cpython-314.pyc
│   │   └── api_response.py
│   ├── utility
│   │   ├── __init__.py
│   │   ├── __pycache__
│   │   │   ├── __init__.cpython-314.pyc
│   │   │   ├── convert_utility.cpython-314.pyc
│   │   │   ├── fun_math_utility.cpython-314.pyc
│   │   │   ├── geometry_utility.cpython-314.pyc
│   │   │   ├── numbers_utility.cpython-314.pyc
│   │   │   ├── sequences_utility.cpython-314.pyc
│   │   │   └── statistics_utility.cpython-314.pyc
│   │   ├── convert_utility.py
│   │   ├── fun_math_utility.py
│   │   ├── geometry_utility.py
│   │   ├── numbers_utility.py
│   │   ├── sequences_utility.py
│   │   ├── statistics_utility.py
│   │   └── utility.py
│   └── uv.lock
└── endpoints.txt

9 directories, 48 files

```

<!-- ## 🗺️ Roadmap

- [x] Numbers — primes, fibonacci, armstrong, perfect, GCD, LCM and more
- [x] Sequences — arithmetic, geometric, collatz, lucas, catalan and more
- [x] Statistics — mean, median, mode, variance, standard deviation
- [x] Probability — dice, cards, coins, lottery, combinations, permutations
- [x] Convert — binary, hex, octal, roman, degrees, radians
- [x] Fun — fizzbuzz, magic square, pi digits, happy numbers, kaprekar
- [x] Health — status, ping, test, system info
- [ ] Geometry — area, perimeter, volume for all shapes
- [ ] Natural language endpoint — "is 17 prime?" via LangChain
- [ ] Rate limiting — slowapi
- [ ] Redis caching for expensive calculations
- [ ] Deploy to Railway

--- -->

## 🪪 **[LICENSE](https://github.com/manakcodes/axiom/blob/main/LICENSE)**
