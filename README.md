# AppImages comunitários

Catálogo independente de **rgnldo**. Os pacotes são não oficiais, sem vínculo
com os mantenedores de [Kelowa](https://github.com/antwny/kelowa).

| Aplicativo | Plataforma | Versão e download | Código |
|---|---|---|---|
| Kelowa Store | Linux x86_64 | [0.7.0-1](https://github.com/rgnldo/kelowa-appimages/releases/tag/kelowa-0.7.0-1) | [Fork](https://github.com/rgnldo/kelowa/tree/63f041925c99876db265768294b9815ff4d58453) |

Baixe o AppImage e `SHA256SUMS` na mesma versão. No diretório de download:

```sh
sha256sum -c SHA256SUMS --ignore-missing
```

Confirme que o **AppImage** foi verificado antes de executá-lo. Para obter
a versão do catálogo com verificação automática, clone este repositório e
execute `python3 baixar.py kelowa`. Repita após `git pull --ff-only` para
obter uma nova versão. O script não executa o aplicativo.

## Distribuição

O código deste catálogo e o Kelowa são GPL-3.0-or-later, sem garantia.
Cada componente de terceiros mantém sua licença. Para o Kelowa, baixe
**Kelowa-0.7.0-1-source.tar.gz** na mesma versão para obter os fontes,
as dependências e as instruções de construção em `COMMUNITY.md`. Os arquivos
automáticos “Source code” do GitHub contêm apenas este catálogo.

Antes de adicionar um pacote, confira a permissão de redistribuição do
aplicativo, do runtime e das bibliotecas. Inclua os avisos, modificações,
datas, licenças e fontes correspondentes. Mantenha-os acessíveis junto
aos binários. A conversão por si só não concede permissão de publicação.

Para publicar, crie uma versão em rascunho neste repositório, envie os
dois arquivos e `SHA256SUMS`, atualize `catalog.json` e esta tabela e
execute `bash publicar.sh kelowa` após revisar as licenças. O script confere
os arquivos com o catálogo antes de publicar. Não envie binários ao Git.
O modelo opcional `publish.yml.example` pode ser instalado como
`.github/workflows/publish.yml` com permissão para gravar workflows.
