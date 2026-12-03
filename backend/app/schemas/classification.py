from pydantic import BaseModel, ConfigDict, Field, field_validator


class ClassificationResult(BaseModel):
    """Esquema de respuesta para la clasificación de residuos."""

    model_config = ConfigDict(str_strip_whitespace=True)

    material: str = Field(
        ...,
        min_length=1,
        description="Material detectado (ej. plastico, papel, vidrio, pila o 'desconocido').",
    )
    bin_color: str = Field(
        ...,
        min_length=1,
        description="Color de caneca o 'Ninguna' para baja confianza o residuos sin caneca asignada.",
    )
    recyclable: bool = Field(
        ...,
        description="Indica si el residuo es reciclable.",
    )
    confidence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Nivel de confianza entre 0.0 y 1.0.",
    )
    instruction: str = Field(
        ...,
        min_length=1,
        description="Instrucción de disposición para la tarjeta del frontend.",
    )

    @field_validator("material", "bin_color", "instruction")
    @classmethod
    def validate_non_empty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("El campo no puede estar vacío ni contener solo espacios.")
        return value