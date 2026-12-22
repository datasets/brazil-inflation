Prices in Brazil rose 82% in a single month, March 1990, and 6,800% in the year to April 1990. The Real Plan, which brought in a new currency in July 1994, ended that: inflation over 12 months fell from 4,900% to 33% in its first year, and stood at 4.8% in November 2026. This dataset gives the official inflation rate (the IPCA, or broad consumer price index) for every month since January 1980, by month and over 12 months, with a price index and the currency people were using at the time.

Updated monthly, after the new figure comes out around the 10th (see Upkeep).

## What stands out

- **Prices are a trillion times higher.** What cost 1 cruzeiro at the end of 1979 would cost about a trillion cruzeiros today. Brazil changed currency five times on the way, and one real stands for 2.75 trillion of those cruzeiros.
- **At the worst, prices doubled in five weeks.** That was the pace of March 1990.
- **Four of the five new currencies did not last.** The cruzado came in on 28 February 1986 with a [price freeze](https://bfi.uchicago.edu/wp-content/uploads/2019/03/The-Case-of-Brazil.pdf), and prices were rising 12% a month by December. Three more followed, and the last of them, the cruzeiro real, survived 11 months.
- **The Real Plan worked almost at once.** Prices rose 47% in June 1994, 7% in July and 2% in August. They have risen about ninefold in the 32 years since; in the six months before the real they had risen almost as much.
- **Double digits have come back three times since 1996.** Inflation over 12 months reached 17% in May 2003, 11% in January 2016 and 12% in April 2022. The low was 1.7%, at the turn of 1999.

## Data

### data/monthly.csv

One row per month since January 1980.

- `date`: month (YYYY-MM).
- `monthly_change`: change in prices on the month before, %.
- `annual_change`: change on the same month a year earlier, %. Starts in December 1980.
- `index`: price level, December 1993 = 100.
- `currency`, `currency_code`: the currency in use for most of the month, and its ISO code. Two currencies were called cruzeiro: BRB until 1986 and BRE from 1990.

### data/annual.csv

One row per complete year: `annual_change` from December to December (the figure usually quoted as Brazil's inflation for the year), the largest monthly change and its month, and the index and currency in December.

### data/currencies.csv

The six currencies since 1980: first and last day, how many units of the old currency bought one of the new, and how many cruzeiros of 1980 each unit replaced.

## Caveats

- **The index ignores currency changes.** It tracks what the same basket costs, whatever the money is called. To compare amounts in different currencies, use `currencies.csv` as well.
- **The index is worked out here.** It chains the published monthly changes, which are rounded to two decimals. It uses the same base as IBGE's own index and is within 0.1% of it throughout.

## Source and licence

Source: Banco Central do Brasil, time series system (SGS), series 433 (IPCA, monthly change) and 13522 (IPCA, change over 12 months), from its [data API](https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json&dataInicial=01/01/2020&dataFinal=31/12/2029), retrieved 22 December 2026. The IPCA is compiled by IBGE, Brazil's statistics office. Currency dates and exchange rates: Banco Central do Brasil, [Brazilian Monetary System Reforms](https://www.bcb.gov.br/ingles/museu-espacos/refmone-i.asp?frame=1). The files as downloaded are in [`archive/`](https://github.com/datasets/brazil-inflation/tree/main/archive).

Licence: Open Database License (ODbL) 1.0. The central bank's [open data portal](https://dadosabertos.bcb.gov.br/pages/perguntas-frequentes) defines open data as published "sob licença aberta que permita sua livre utilização, consumo ou cruzamento" (under an open licence allowing free use, consumption or combination) and marks its catalogue ODbL, including [IPCA breakdowns](https://dadosabertos.bcb.gov.br/dataset/10844-indice-de-precos-ao-consumidor-amplo-ipca---servicos) from the same system. The two headline series used here had no catalogue page of their own when we checked, so we apply the licence the rest carry. Credit the Banco Central do Brasil and IBGE. Index, annual table and currency columns by DataHub.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/brazil-inflation/blob/main/.github/workflows/update.yml) downloads both series on the 13th and 20th of each month. The build stops if the fields change, a month is missing or the published 12-month change disagrees with the index. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
