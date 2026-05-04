from aiogram.fsm.state import State, StatesGroup


class OrderStates(StatesGroup):
    entering_room_size = State()
    entering_name = State()
    entering_phone = State()
    entering_address = State()
    confirming = State()


class ServiceStates(StatesGroup):
    entering_problem = State()
    entering_address = State()
    entering_preferred_time = State()
    confirming = State()


class ConsultationStates(StatesGroup):
    entering_question = State()


class AdminAddProductStates(StatesGroup):
    choosing_category = State()
    entering_series = State()
    entering_name = State()
    entering_btu = State()
    entering_area_min = State()
    entering_area_max = State()
    entering_price = State()
    entering_features = State()
    entering_warranty = State()
    uploading_photo = State()
