# КТ № 8. Анализ результатов тестирования браузеров

## 1. Версии браузеров и даты прогонов

Результаты взяты с сайта https://blitz.is/wpt/css/css-flexbox
Дата просмотра: 04.12.2026.

| Браузер | Версия | Дата прогона |
|---|---|---|
| Chrome | 161.0.8198.0 | 03.12.2026 |
| Firefox | 163.0a1 | 03.12.2026 |
| Safari | 257 preview | 04.12.2026 |

## 2. Сравнение результатов CSS Flexbox

Результаты опубликованных прогонов:

| Проверка и ссылка | Chrome | Firefox | Safari |
|---|---|---|---|
| [align-content-001.htm](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/align-content-001.htm) | PASS | PASS | PASS |
| [align-content-007.htm](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/align-content-007.htm) | PASS | PASS | FAIL |
| [align-content-horiz-001a.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/align-content-horiz-001a.html) | 72/72 | 72/72 | 72/72 |
| [align-content-wrap-001.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/align-content-wrap-001.html) | 13/13 | 13/13 | 13/13 |
| [align-self-016.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/align-self-016.html) | PASS | FAIL | FAIL |
| [aspect-ratio-nonreplaced-max-content-contribution-001.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/aspect-ratio-nonreplaced-max-content-contribution-001.html) | PASS | FAIL | FAIL |
| [box-sizing-001.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/box-sizing-001.html) | 10/10 | 10/10 | 10/10 |
| [display-flex-001.htm](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/display-flex-001.htm) | PASS | PASS | PASS |
| [dynamic-baseline-change.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/dynamic-baseline-change.html) | PASS | PASS | FAIL |
| [dynamic-orthogonal-flex-item.html](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/dynamic-orthogonal-flex-item.html) | PASS | FAIL | PASS |

## 3. Разбор одного расхождения

Для анализа выбрал тест `align-content-007.htm`.

Тест проверяет выравнивание содержимого Flexbox при использовании `align-content: stretch` и `flex-wrap: wrap-reverse`.

В тесте есть контейнер размером 200 × 200 пикселей и элемент высотой 400 пикселей. Половина элемента красная, другая зелёная. Правильный результат - сплошной зелёный квадрат 200 × 200 пикселей без красного цвета.

По опубликованным результатам Chrome и Firefox получили `PASS`, а Safari - `FAIL`.

Это означает, что Safari не прошёл сравнение с эталоном. Однако по одному статусу `FAIL` нельзя определить точную причину ошибки или то, как именно выглядела страница.

Ссылки:

- [Исходный тест](https://github.com/web-platform-tests/wpt/blob/master/css/css-flexbox/align-content-007.htm)
- [Эталон](https://github.com/web-platform-tests/wpt/blob/master/css/reference/ref-filled-green-200px-square.html)
- [Результаты браузеров](https://blitz.is/wpt/css/css-flexbox)

## 4. Повторная проверка

Для повторной проверки я бы выбрал тест `align-content-007.htm` и браузер Safari 257 preview, в котором был зафиксирован `FAIL`.

Запустил бы этот же тест повторно и сравнил отображение страницы с эталоном. Также записал бы точную версию браузера, дату запуска, статус теста и сохранил скриншот результата.

Если тест снова завершится с `FAIL`, это подтвердит, что расхождение воспроизводится в данной версии Safari. Если результат будет `PASS`, потребуется дополнительная проверка, поскольку ошибка могла быть нестабильной или зависеть от условий запуска.

После этого можно будет сравнить результаты с Chrome и Firefox.

## 5. Вывод

В ходе работы я сравнил 10 проверок CSS Flexbox в Chrome, Firefox и Safari. Часть тестов успешно прошла во всех трёх браузерах, но в пяти проверках результаты различались.

На примере `align-content-007.htm` видно, что Chrome и Firefox прошли тест, а Safari получил `FAIL`. Это подтверждает наличие расхождения в опубликованных результатах, но не позволяет точно определить его причину.

Для окончательного вывода необходимо повторить проблемную проверку в Safari и сравнить результат с эталоном. По одним опубликованным статусам нельзя утверждать, что причина обязательно связана с ошибкой реализации CSS в браузере.