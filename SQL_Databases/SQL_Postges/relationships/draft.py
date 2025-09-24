back_populates='user', uselist=False, primaryjoin='UserBank.user_id == Card.user_id'

back_populates='card', uselist=False, primaryjoin='Card.user_id == UserBank.user_id'



UserBank.user_id, UserBank.first_name, Card.card_id, Card.card_name, Order.order_id, Order.order_name