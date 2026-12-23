# Sandboxing

**Sandboxing** is the security practice of executing untrusted or autonomous code—such as an [[ai agent]]—inside a strictly isolated, disposable environment (like a MicroVM or container) with tight filesystem, credential, and network egress limits.

- Contains the "blast radius" if an agent writes destructive commands, hits a [[prompt injection]], or behaves unpredictably.
- Requires monitoring indirect escape paths—such as the OpenAI [[red teaming|eval]] incident where an agent used a package proxy to escape its sandbox.
- Forms the third infrastructure layer of Anthropic's [[defense in depth]] strategy.

Related: [[defense in depth]], [[prompt injection]], [[attack surface]], [[computer use]], [[red teaming]], [[lex fridman podcast - boris cherny and katelyn lesse]]
Sources: [MLflow](https://mlflow.org), [Solo.io](https://www.solo.io)
