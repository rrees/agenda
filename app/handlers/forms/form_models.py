from wtforms import DateField, Form, StringField, TextAreaField, validators


class ExampleForm(Form):
    field = StringField(
        "field",
        [
            validators.InputRequired(),
        ],
    )


class AgendaItemForm(Form):
    name = StringField("Name", [validators.InputRequired(), validators.Length(max=200)])
    occurrence_date = DateField("Occurrence date", [validators.InputRequired()])
    end_date = DateField("End date", [validators.Optional()])
    notes = TextAreaField("Notes", [validators.Optional()])

    def validate_end_date(self, field):
        if field.data and self.occurrence_date.data and field.data < self.occurrence_date.data:
            raise validators.ValidationError("End date must be on or after the occurrence date.")
