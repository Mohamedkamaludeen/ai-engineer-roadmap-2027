"""Memory and parameter arithmetic (task 12.p04)

The problem is described in assessments/coding/12-fine-tuning.md
"""
def full_training_gb(billions):
    # float32 weights + gradients + two AdamW states
    return billions * 4 * 4


def lora_params(layers, d_in, d_out, r, modules):
    return layers * modules * r * (d_in + d_out)


def qlora_gb(billions, trainable):
    base = billions * 0.5
    adapters = trainable * 4 * 4 / 1e9
    return base, adapters


print("full fine-tuning 8B:", full_training_gb(8), "GB before activations")
trainable = lora_params(layers=32, d_in=4096, d_out=4096, r=16, modules=2)
print("LoRA parameters:", f"{trainable:,}", f"({trainable / 8e9:.3%} of the model)")
base, adapters = qlora_gb(8, trainable)
print("QLoRA base:", base, "GB, adapters with optimiser:", round(adapters, 2), "GB")
print("adapter file at 16-bit:", round(trainable * 2 / 1e6, 1), "MB")
