import asyncio

async def my_async_function():
    await asyncio.sleep(1)
    return "Результат"

# Створимо корутину, але ще не виконаємо її
coroutine = my_async_function()  # Це не викликає функцію, а повертає карутину

# Виконаємо карутину за допомогою await
async def main():
    result = await coroutine
    print(result)

# Запускаємо асинхронний цикл подій
asyncio.run(main())
