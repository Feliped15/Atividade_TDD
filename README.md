# Atividade_TDD
REQ-01: Adicionar Tarefa<br>
TEST-01: O sistema deve ser capaz de receber um nome e uma descrição e, com isso, criar uma nova tarefa na nossa lista.<br>
TEST-02: Se tentarmos criar uma tarefa sem um nome (ou com um nome vazio), o sistema deve gerar um erro, impedindo a criação.<br>
REQ-02: Marcar Tarefa como Concluída<br>
TEST-03: Ao selecionar uma tarefa existente, seu status deve ser alterado para "concluída".<br>
TEST-04: Uma tentativa de marcar como concluída uma tarefa que já está nesse estado não deve surtir efeito ou deve nos avisar que a ação não é necessária.<br>
REQ-03: Marcar Tarefa como em Andamento<br>
TEST-05: Deve ser possível alterar o status de uma tarefa para "em andamento".<br>
TEST-06: Não devemos conseguir marcar uma tarefa como "em andamento" se ela já foi "concluída".<br>
REQ-04: Editar Tarefa<br>
TEST-07: O sistema deve permitir a atualização do nome e da descrição de uma tarefa já existente.<br>
TEST-08: Uma tentativa de editar uma tarefa que não existe deve resultar em um erro.<br>
REQ-05: Excluir Tarefa<br>
TEST-09: Uma tarefa existente deve poder ser removida permanentemente da lista.<br>
TEST-10: Se tentarmos excluir uma tarefa que não existe, o sistema deve nos informar do erro.<br>
