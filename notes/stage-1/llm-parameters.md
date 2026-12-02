# LLM Parameters

## 1. Temperature

Temperature controls the randomness of token selection during generation.

### Low Temperature

- Makes output more predictable.
- Generally favors higher-probability tokens.
- Useful when consistent responses are preferred.

### High Temperature

- Makes output more varied.
- Allows lower-probability tokens to have a greater chance of being selected.
- Useful when creative or diverse responses are preferred.

### Example

```text
Temperature = 0
```

The output generally becomes more predictable.

```text
Temperature = 1
```

The model uses its normal sampling distribution, depending on the provider.

Higher temperature does not guarantee a better response.

---

## 2. Max Output Tokens

Max output tokens controls the maximum number of tokens the model can generate in its response.

It does not control the maximum number of input tokens.

### Example

```text
max_output_tokens = 100
```

The model can generate up to 100 output tokens, subject to the provider's limits and response behavior.

If the response reaches the limit before completion, it may be truncated.

---

## 3. Top-K Sampling

Top-K limits the model's next-token choices to the K most likely tokens.

The model then selects from those candidates.

### Example

Suppose the model predicts:

| Token | Probability |
|---|---:|
| Billing | 40% |
| Account | 25% |
| Technical | 20% |
| General | 10% |
| Other | 5% |

If:

```text
Top-K = 3
```

The candidate tokens are:

- Billing
- Account
- Technical

The remaining tokens are excluded from selection for that step.

### Different K Values

| Top-K | Candidate tokens |
|---|---|
| K = 1 | One most likely token |
| K = 2 | Two most likely tokens |
| K = 3 | Three most likely tokens |

Top-K is applied at each token generation step, not to the entire response.

### Why Use Top-K?

Top-K gives us control over the number of candidate tokens.

It can:
- Limit unlikely token choices.
- Control the variety of generated text.
- Reduce the chance of unusual, low-probability token choices.

Top-K does not guarantee that the model's response will be correct.

---

## 4. Top-P Sampling

Top-P is also called **nucleus sampling**.

It limits the model's next-token choices based on a cumulative probability threshold.

The model selects the smallest group of likely tokens whose combined probability reaches the specified threshold.

### Example

Suppose the model predicts:

| Token | Probability |
|---|---:|
| Billing | 40% |
| Account | 30% |
| Technical | 20% |
| General | 7% |
| Other | 3% |

If:

```text
Top-P = 0.90
```

The cumulative probabilities are:

- Billing: 40%
- Billing + Account: 70%
- Billing + Account + Technical: 90%

The candidate group becomes:

- Billing
- Account
- Technical

The model samples from this group.

### Different Top-P Values

| Top-P | Effect |
|---|---|
| 0.50 | Restricts choices to a smaller group of likely tokens |
| 0.70 | Allows a broader group |
| 0.90 | Allows more candidate tokens |
| 1.00 | Includes the full probability distribution |

The actual candidate group depends on the model's probability distribution.

---

## 5. Top-K vs Top-P

| Top-K | Top-P |
|---|---|
| Keeps a fixed number of candidates | Keeps candidates until a probability threshold is reached |
| Example: K = 3 | Example: P = 0.90 |
| Candidate count is fixed | Candidate count can vary |

Both restrict the candidate tokens for the next generation step.

---

## 6. Deterministic vs. Nondeterministic Output

### Deterministic Output

A deterministic system produces the same output for the same input under the same conditions.

Example:

```text
Input: 2 + 2
Output: 4
```

### Nondeterministic Output

A nondeterministic system may produce different outputs for the same input.

LLMs can produce different responses because they generate text using probability-based token selection.

### Example

Prompt:

```text
Suggest a category for this ticket.
```

Possible responses:

```text
Billing
```

or

```text
Account
```

### What Can Affect Output Variation?

- Temperature
- Top-K
- Top-P
- Model and provider implementation

Lower temperature generally makes output more predictable, but it does not guarantee identical results across every model or provider.

---

## 7. Important Points

- Temperature influences the randomness of token selection.
- Max output tokens limits the response length.
- Top-K limits the number of candidate tokens.
- Top-P limits candidates using cumulative probability.
- Top-K and Top-P operate on next-token candidates.
- Deterministic output means the same result under the same conditions.
- Nondeterministic output may vary for the same input.
- Temperature 0 does not guarantee identical output in every situation.
- Not every provider supports every parameter.

---

## Stage 1 Application

For our Ticket Triage Classifier:

- We want consistent classifications.
- We will configure generation parameters carefully.
- We will not depend on Top-K or Top-P unless our selected provider supports them and we have a reason to use them.
- We will validate the output using Pydantic.
- We will evaluate classification quality rather than relying on parameter settings alone.