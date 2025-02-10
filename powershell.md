# Extras powershell

Se o powershell não estiver permissão de execução,
Para ver as permissões execute:

```powershell
Get-ExecutionPolicy -List
```

Para alterar as permissões execute o powershell no modo administrador e execute:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope LocalMachine
```

Definir variável de ambiente do windows

```powershell
[System.Environment]::SetEnvironmentVariable('<NOME_VARIAVEL>', '<Valor>')
```

Remover variável de ambiente do windows

```powershell
[System.Environment]::SetEnvironmentVariable('<NOME_VARIAVEL>', '')
```

Listar todas as variáveis de ambiente do windows

```powershell
dir env:
```

Listar o valor de uma variável do ambiente windows

```powershell
$Env:<variável>
```
