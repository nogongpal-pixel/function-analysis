# 소포모어의 꿈 함수와 영점의 간격

$$
F(z)=z\int_0^1 x^{-zx}\,dx=\sum_{n=1}^{\infty}\frac{z^n}{n^n}
$$

실수축에서 이 함수는 원점에서만 0이 된다. 복소평면에서는 무한히 많은 영점이 거의 일정한 간격으로 나타난다. 그 간격이 언제 줄어들고 다시 늘어나는지, 미분하면 실수 영점은 어디로 이동하는지 연구했다.

[한국어 연구 노트 · 22쪽](research.pdf)　·　[대화형 그래프 내려받기](https://github.com/nogongpal-pixel/function-analysis/raw/refs/heads/main/explorer.html)　·　[복소 영점 표](roots/zeros.csv)　·　[도함수의 실수 영점 표](extrema/real.csv)

**Model ID:** GPT-6 (exact ID unavailable)

**검토 상태**　연구 노트의 해석적 논증과 구간 연산을 자체 검토했다. 문헌상 우선권은 확인하지 않았다. 동료 심사나 형식 증명을 거치지 않았다.

## 21번째와 42번째에서 일어나는 서로 다른 변화

위쪽 반평면의 영점을 아래에서부터 $z_k=X_k+iY_k$로 세고, $d_k=Y_{k+1}-Y_k$로 놓는다. 여기서 측정하는 간격은 두 영점의 허수부 차이다.

![세로축은 간격과 2πe의 차이를 백만 배로 확대한 값이다. 21번째에서 음수가 되고 42번째에서 최솟값을 갖는다.](paper/gaps.svg)

- 처음 20개 간격은 $2\pi e$보다 크다. 21번째 간격은 이 기준보다 약 $8.12\times10^{-8}$ 작다.
- 42번째와 43번째 영점 사이의 높이 차이가 약 $17.079382621373$으로 가장 작다. 이후 간격은 증가하며 $2\pi e\approx17.079468445347$로 수렴한다.
- 높이의 오차 $\delta_k=Y_k-2\pi e(k-1/8)$는 항상 양수이며 21번째에서 가장 크다. 두 변화의 관계는 $\delta_{k+1}-\delta_k=d_k-2\pi e$로 설명된다.

첫 500개 영점은 급수와 적분으로 각각 검증했다. $k\ge480$인 경우는 영점들을 잇는 해석적 곡선의 두 좌표가 볼록함을 보여 처리했다. 두 구간의 논증은 연구 노트 14–18쪽에 있다.

## 주요 결과와 읽는 순서

| 쪽 | 주제 | 결과 |
|---|---|---|
| 1–4 | 그래프와 적분 | $F(1)=1.29128599706266\ldots$이고 최솟값은 약 $-1.687733607267$이다. |
| 5–7 | 고계도함수 | $F^{(m)}$의 실수 영점 $x_m$은 차수마다 하나다. $x_m-x_{m+1}$은 $e$보다 크고 $e$로 감소한다. |
| 8–11 | 복소 영점 | 원점과 켤레쌍이 영점 전부이며 모두 단순하다. 양의 정수 $k$마다 $(2k-1)\pi e<Y_k<(2k+1)\pi e$인 영점이 정확히 하나 있다. |
| 12–13 | 표준 곱과 제타 함수 | 영점으로 만든 $\mathcal Z_F(s)$는 전해석함수로 연장되며 $\mathcal Z_F(2)=-5/432$이다. |
| 14–18 | 간격의 전 구간 판정 | 유한 구간 연산과 큰 번호에 대한 해석적 부등식을 결합했다. |
| 19–20 | $\mathcal Z_F$의 실수 영점 | 양의 실수 영점들을 각각 하나씩 포함하는 구간을 정했다. 첫 영점은 약 $3.62124067$이다. |
| 21–22 | 리만 제타 함수와 문헌 | 뮌츠 공식을 적용한 적분, 원문 대조, 결과의 검증 범위를 정리했다. |

가장 낮은 복소 영점은 $z_1\approx-4.304780211571+14.945078253705i$이다. 12쪽의 표준 곱에서 다음 합이 나온다.

$$
\sum_{k\ge1}\operatorname{Re}\frac{1}{z_k}=\frac{1}{4e}-\frac18,\qquad
\sum_{k\ge1}\operatorname{Re}\frac{1}{z_k^2}=-\frac5{864}.
$$

### 제타 함수를 구별해서 읽기

이 노트에서 영점으로 정의한 함수는 주로그를 사용한다.

$$
\mathcal Z_F(s)=\sum_{k\ge1}\left[(-z_k)^{-s}+(-\overline{z_k})^{-s}\right],\qquad \operatorname{Re}s>1 .
$$

리만 제타 함수 $\zeta(s)$는 영점들의 등간격 근사를 합할 때 등장한다. 21쪽에서는 함수값 $F(e^{-jt})$의 합을 멜린 변환해서 임계대에서 $\zeta(s)$와 영점이 일치하는 적분도 얻는다. 이 결과에서 $F(z)$의 영점과 리만 제타 함수의 영점 사이의 일대일 대응은 따라오지 않는다.

## 그래프 사용법

[explorer.html](explorer.html)을 내려받아 브라우저로 열면 인터넷 없이도 작동한다. 영점 간격, 기준 높이와의 차이, 복소 영점의 위치, 실수축의 함수값, 도함수의 영점 이동, 고차 근사를 볼 수 있다. 점을 누르거나 방향키로 슬라이더를 조절한다. **현재 데이터 저장**은 선택한 그래프의 전체 표를 CSV로 내보낸다.

## 계산 재현

저장한 입력과 결과물의 체크섬 확인에는 Python 표준 라이브러리만 필요하다.

~~~sh
python verify.py
~~~

전체 계산에는 Python 3.12.14, python-flint 0.9.0, FLINT 3.6.0을 사용했다. 저장소 루트에서 다음 명령을 실행하면 새 임시 폴더에서 다섯 검사를 순서대로 실행하고 기록된 결과와 대조한다. 검증식에 `assert`를 사용하므로 최적화 옵션 `-O`를 끈다.

~~~sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python verify.py --rerun
~~~

| 계산 | 출력 | 보증 범위 |
|---|---|---|
| [zeros.py](zeros.py) | [복소 영점 500개](roots/zeros.csv) | 십진 중심에서 반지름 $10^{-28}$인 각 원판에 영점 하나 |
| [real.py](real.py) | [실수 영점 110개](extrema/real.csv) | 1–100차와 추가 10개 차수에서 중심 양옆 $10^{-25}$의 부호 |
| [audit.py](audit.py) | [적분 검산](integral-check/check.txt) | 500개 원판, 실수 구간 끝점 220개, 이웃한 차 499개와 이차 차분 498개 |
| [bounds.py](bounds.py) | [부등식 상수](tail-proof/bounds.txt) | 15–18쪽에서 단조성을 적용한 뒤 필요한 끝점의 수치 부등식 |
| [spectral.py](spectral.py) | [제타 함수의 양의 실수 영점 8개](spectral-check/positive.csv) | 앞의 원판과 해석적 꼬리 상계를 사용한 구간 양 끝의 부호 |

**표를 읽을 때**　복소 영점 CSV의 `gap_from_previous_minus_2pi_e` 값은 해당 행과 **앞 행**의 차이를 기준으로 한다. 따라서 $d_{21}-2\pi e$는 22번째 행에 있다. 인증에는 중심과 반지름을 사용한다. 보정값 등 별도 열의 숫자는 읽기 편하게 반올림했다.

각 실행의 `manifest.json`은 당시의 입력 해시와 실행 결과를 기록한다. 첫 네 검증은 이 저장소를 만들기 전에 실행했으므로 해당 실행의 커밋 값은 `unavailable`이다. 급수와 원래 적분은 서로 다른 평가 방식이고 둘 다 FLINT의 구간 연산에 의존한다. 실행 성공만으로 노트의 무한 구간 논증이 검증되지는 않는다.

### 그래프와 PDF 다시 만들기

~~~sh
python make_explorer.py
bash build_paper.sh
~~~

첫 명령은 표준 라이브러리로 HTML과 README 그래프를 만든다. 두 번째 명령은 저장소의 벡터 그림과 XeLaTeX를 사용해 연구 노트를 두 번 조판한다. `xetexko`와 Open Sans, Noto Serif CJK KR, Noto Sans CJK KR, Latin Modern 글꼴이 필요하다. PDF 그림 자체를 다시 만들려면 아래 명령을 먼저 실행한다. 그림 생성기는 Linux의 DejaVu Sans 글꼴 경로를 사용한다.

~~~sh
python -m pip install -r paper/requirements.txt
(cd paper && python figures.py)
~~~

## 주요 문헌

- [E. Lindelöf, 1902, 1316쪽 식 (3)](https://archive.org/details/comptes-rendus-hebdomadaires-academie-des-sciences_1902-12-29_135_26/page/n39/mode/1up)
- [G. Román, Extension of the Sophomore’s Dream, 명제 2](https://doi.org/10.2478/auom-2021-0014)
- [V. Yu. Irkhin, arXiv:2501.10936v7, 식 (3)–(4), (28), (51)](https://arxiv.org/pdf/2501.10936v7)
- [H. Lima, On Müntz-type formulas related to the Riemann zeta function, 식 (3.1)](https://arxiv.org/pdf/1705.09386v1)
