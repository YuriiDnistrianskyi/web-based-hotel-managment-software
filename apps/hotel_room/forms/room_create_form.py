from django import forms

from apps.hotel_room.models import HotelRoom


class RoomCreateForm(forms.ModelForm):
    class Meta:
        model = HotelRoom
        fields = [
            'number',
            'discription',
            'image',
            'capacity',
            'price',
            'type',
            'status'
        ]
        widgets = {
            'number': forms.NumberInput(attrs={
                'min': 1
            }),
            'discription': forms.TextInput(),
            'capacity': forms.NumberInput(attrs={
                'min': 1,
            }),
            'price': forms.NumberInput(attrs={
                'min': 1
            }),
            'type': forms.Select(),
            'status': forms.Select()
        }

    def clean(self):
        try:
            cleaned_data = super().clean()
            number = int(cleaned_data.get('number'))
            if number <= 0:
                raise forms.ValidationError('The number must be positive')
            return cleaned_data
        except ValueError:
            raise forms.ValidationError('Cannot convert the number')
