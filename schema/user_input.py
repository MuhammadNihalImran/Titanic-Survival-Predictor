from pydantic import BaseModel,Field, computed_field, field_validator
from typing import Annotated,Literal

class InputData(BaseModel):
    Age:Annotated[int, Field(gt=0,lt=120, description="Age must be a positive integer between 0 and 120")]
    Fare:Annotated[float, Field(gt=0,lt=100000, description="Fare must be a positive float between 0 and 100000")]
    Pclass:Annotated[Literal[1,2,3], Field(description="Pclass must be either 1, 2, or 3")]
    Sex:Annotated[Literal['male','female'], Field(description=" Sex must be either 'male' or 'female'")]
    Embarked:Annotated[Literal['C','Q','S'], Field(description="Embarked must be either 'C', 'Q', or 'S'")]
    FamilySize:Annotated[int, Field(gt=0,lt=20, description="FamilySize must be a positive integer between 0 and 20")]

    @field_validator("Sex", mode="before")
    @classmethod
    def normalize_sex(cls, value):
        if isinstance(value, str):
            return value.lower()
        return value
    
    @field_validator("Embarked", mode="before")
    @classmethod
    def normalize_embarked(cls, value):
        if isinstance(value, str):
            return value.upper()
        return value
    
    @computed_field
    @property
    def Sex_male(self) -> int:
        return 1 if self.Sex == "male" else 0


    @computed_field
    @property
    def Pclass_2(self) -> int:
        return 1 if self.Pclass == 2 else 0


    @computed_field
    @property
    def Pclass_3(self) -> int:
        return 1 if self.Pclass == 3 else 0


    @computed_field
    @property
    def Embarked_Q(self) -> int:
        return 1 if self.Embarked == "Q" else 0


    @computed_field
    @property
    def Embarked_S(self) -> int:
        return 1 if self.Embarked == "S" else 0


    @computed_field
    @property
    def family_size_Large(self) -> int:
        return 1 if self.FamilySize >= 5 else 0


    @computed_field
    @property
    def family_size_Medium(self) -> int:
        return 1 if 3 <= self.FamilySize < 5 else 0