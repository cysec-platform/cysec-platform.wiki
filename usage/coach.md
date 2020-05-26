# Coach

A coach is a smart questionnaire. Read [this page](../../../coach-smesec/-/wikis/coaches) for a detailed explanation.

To open a coach, click on the title of a coach, `continue` or `restart`.
You can also enter following url in your browser:

```
<instance>/app/coach.jsp?fqcn=<fqcn>&question=<question_id>
```

- `instance`: is the application context.
- `fqcn`: is the coach context. Read more information [here](../../../coach-smesec/-/wikis/framework/coach-context).
- `question_id`: is the identifier of the question. The question must be present inside the coach, which is referred by the context of the coach.

Thus each question has its page:

![coach](images/coach/coach.png)

## Question

Detailed documentation of questions can be found [here](../../../coach-smesec/-/wikis/coaches#questions).

The question text is always shown:

![question_text](images/coach/question_text.png)

## Options

The option or options of a question depends on the [type](../../../coach-smesec/-/wikis/coaches#question-types) of a question. Read a detailed description of the options [here](../../../coach-smesec/-/wikis/coaches#options).

A text question is shown below:

![option_text](images/coach/option_text.png)

## Instruction

Instructions are optional pages located on the right side. These pages contain additional information about complementing the current question.

![image](images/coach/image.png)

Read more information about the instruction [here](coaches#instructions).

## Pagination

At the bottom of the page is the pagination. You can navigate through the coach by clicking on one of the hexagons, or you can click on `next`.

![image](images/coach/pagination.png)

Each hexagon represents a question of the coach. The present (visible) questions can vary if they are present or not depends on your answers.

If you click on `next`, then you will be redirected to the next present question.

