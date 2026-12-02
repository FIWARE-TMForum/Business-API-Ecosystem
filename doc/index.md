# Overview

```{only} html
[![FIWARE Data Monetization](https://img.shields.io/badge/FIWARE-Data_Monetization-51b6a3.svg?logo=data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABsAAAAVCAYAAAC33pUlAAAABHNCSVQICAgIfAhkiAAAA8NJREFUSEuVlUtIFlEUx+eO+j3Uz8wSLLJ3pBiBUljRu1WLCAKXbXpQEUFERSQF0aKVFAUVrSJalNXGgmphFEhQiZEIPQwKLbEUK7VvZrRvbr8zzjfNl4/swplz7rn/8z/33HtmRhn/MWzbXmloHVeG0a+VSmAXorXS+oehVD9+0zDN9mgk8n0sWtYnHo5tT9daH4BsM+THQC8naK02jCZ83/HlKaVSzBey1sm8BP9nnUpdjOfl/Qyzj5ust6cnO5FItJLoJqB6yJ4QuNcjVOohegpihshS4F6S7DTVVlNtFFxzNBa7kcaEwUGcbVnH8xOJD67WG9n1NILuKtOsQG9FngOc+lciic1iQ8uQGhJ1kVAKKXUs60RoQ5km93IfaREvuoFj7PZsy9rGXE9G/NhBsDOJ63Acp1J82eFU7OIVO1OxWGwpSU5hb0GqfMydMHYSdiMVnncNY5Vy3VbwRUEydvEaRxmAOSSqJMlJISTxS9YWTYLcg3B253xsPkc5lXk3XLlwrPLuDPKDqDIutzYaj3eweMkPeCCahO3+fEIF8SfLtg/5oI3Mh0ylKM4YRBaYzuBgPuRnBYD3mmhA1X5Aka8NKl4nNz7BaKTzSgsLCzWbvyo4eK9r15WwLKRAmmCXXDoA1kaG2F4jWFbgkxUnlcrB/xj5iHxFPiBN4JekY4nZ6ccOiQ87hgwhe+TOdogT1nfpgEDTvYAucIwHxBfNyhpGrR+F8x00WD33VCNTOr/Wd+9C51Ben7S0ZJUq3qZJ2OkZz+cL87ZfWuePlwRcHZjeUMxFwTrJZAJfSvyWZc1VgORTY8rBcubetdiOk+CO+jPOcCRTF+oZ0okUIyuQeSNL/lPrulg8flhmJHmE2gBpE9xrJNkwpN4rQIIyujGoELCQz8ggG38iGzjKkXufJ2Klun1iu65bnJub2yut3xbEK3UvsDEInCmvA6YjMeE1bCn8F9JBe1eAnS2JksmkIlEDfi8R46kkEkMWdqOv+AvS9rcp2bvk8OAESvgox7h4aWNMLd32jSMLvuwDAwORSE7Oe3ZRKrFwvYGrPOBJ2nZ20Op/mqKNzgraOTPt6Bnx5citUINIczX/jUw3xGL2+ia8KAvsvp0ePoL5hXkXO5YvQYSFAiqcJX8E/gyX8QUvv8eh9XUq3h7mE9tLJoNKqnhHXmCO+dtJ4ybSkH1jc9XRaHTMz1tATBe2UEkeAdKu/zWIkUbZxD+veLxEQhhUFmbnvOezsJrk+zmqMo6vIL2OXzPvQ8v7dgtpoQnkF/LP8Ruu9zXdJHg4igAAAABJRU5ErkJgggA=)](https://www.fiware.org/developers/catalogue)
[![stackoverflow tag: fiware](https://img.shields.io/badge/tag-fiware-orange.svg?logo=stackoverflow)](http://stackoverflow.com/questions/tagged/fiware)
```

This project is part of [FIWARE](https://www.fiware.org) and has been made in collaboration with the [TM Forum](https://www.tmforum.org).

The Business API Ecosystem combines the FIWARE Business Framework with [FIWARE's implementation of the TM Forum APIs](https://github.com/FIWARE/tmforum-api). This component allows the monetization of different kind of assets (both digital and physical) during the whole service life cycle, from offering creation to its charging, accounting and revenue settlement and sharing. The Business API Ecosystem exposes its functionality through TM Forum standard APIs, including catalog management, ordering management, inventory management, usage management, billing, customer, and party APIs.

The Business API Ecosystem is not a single software repository, but it is composed of different projects which work coordinately to provide the complete functionality.

In particular, the Business API Ecosystem is made of the following components:

- *[FIWARE TM Forum APIs](https://github.com/FIWARE/tmforum-api)*: A single repository containing Micronaut services backed by an NGSI-LD broker. The APIs can run as individual services or in the all-in-one application. See the [Configuration Guide](configuration-guide.md#configuring-the-tmf-apis) for their deployment settings and base paths.
- *Business Ecosystem Charging Backend*: Is the component in charge of processing the different pricing models, the accounting information, and the revenue sharing reports. With this information, the Business Ecosystem Charging Backend is able to calculate amounts to be charged, charge customers, and pay sellers.
- *Business Ecosystem Logic Proxy*: Acts as the endpoint for accessing the Business API Ecosystem. On the one hand, it orchestrates the APIs validating user requests, including authentication, authorization, and the content of the request from a business logic point of view. On the other hand, it serves a web portal that can be used to interact with the system.

<!-- stack-versions:start -->
This documentation describes the release `2026.12.01` of the Business API Ecosystem: the Logic Proxy 12.0.0
(with the BAE Frontend 3.0.0), the Charging Backend 12.0.0, and the TM Forum APIs 2.2.1.
<!-- stack-versions:end -->

Feedback, corrections, and documentation requests can be submitted through [GitHub Issues](https://github.com/FIWARE-TMForum/Business-API-Ecosystem/issues/new).

## Index

The User Guide and Administrator Guide describe the default **BAE theme** interface.

- [Installation and Administration Guide](installation-administration-guide.md): The guide for maintainers that explains how to install the BAE.
- [Configuration Guide](configuration-guide.md): Deployment settings, environment variables, and their relationship to settings managed through Administration.
- [Administrator Guide](admin-guide.md): The guide for marketplace administrators managing categories, business settings, features, and public content through the web interface.
- [User Guide](user-guide.md): Profiles, purchasing, inventory, provider specifications and offers, pricing, quotes, and tenders in the web interface.
- [Data Space Integration Guide](dataspace-guide.md): How the marketplace integrates with the FIWARE Data Space Connector, and the data space information of organizations, products, and offers.
- [Plugins Guide](plugins-guide.md): How to develop and manage service and resource plugins, and how providers complete their information.

(documentation)=
```{toctree}
:maxdepth: 2
:caption: Documentation

installation-administration-guide
configuration-guide
admin-guide
user-guide
dataspace-guide
plugins-guide
```
