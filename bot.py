import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
import random

# ID вашего сообщества и секретный ключ
GROUP_ID = 129741835  # Замените на ID вашей группы (только цифры!)
GROUP_TOKEN = 'vk1.a.VulgboCY7UYmrjdC2zkQBKp1zZo385h6fP3-SZsIk2uL_cFMuQwepcu2OxrjJuHa-96509kKrbnJYHYA02WjagzwCkLFUvUipNj3dTpBAGRGHNeo-LH5L5JnJjR6SrlsLMIxYfbBWbDDWU4RMG7DR9SRuAuWDwxab4zYZ38dnvJ5aKjcYD2aan9z_o-hSlaNH6BeuVHe6Mc-oU-c1dgZ0g'  # Замените на ваш токен

# Авторизуемся как сообщество
vk_session = vk_api.VkApi(token=GROUP_TOKEN)
# Работа с сообщениями
vk = vk_session.get_api()
# Работа с Long Poll API
longpoll = VkBotLongPoll(vk_session, 129741835)

def send_message(user_id, message):
    """Функция для отправки сообщения"""
    vk.messages.send(
        user_id=user_id,
        message=message,
        random_id=random.randint(0, 2**64)  # random_id должен быть уникальным для каждого сообщения
    )

# Основной цикл бота
print("Бот запущен...")
for event in longpoll.listen():
    # Слушаем только события типа "новое сообщение"
    if event.type == VkBotEventType.MESSAGE_NEW:
        # event.obj.message содержит информацию о сообщении
        from_id = event.obj.message['from_id']  # ID пользователя, который написал
        text = event.obj.message['text']        # Текст сообщения
        peer_id = event.obj.message['peer_id']  # ID беседы (для лички = from_id)

        print(f'Получено сообщение от {from_id}: "{text}"')

        # Простейшая логика ответа
        if text.lower() == 'привет':
            send_message(peer_id, 'Привет! Я бот!')
        elif text.lower() == 'команды':
            send_message(peer_id, 'Я умею отвечать на "Привет" и "Команды" :)')
        else:
            send_message(peer_id, 'Не понимаю тебя. Напиши "Привет" или "Команды".')