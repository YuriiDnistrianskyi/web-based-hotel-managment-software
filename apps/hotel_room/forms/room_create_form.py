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
