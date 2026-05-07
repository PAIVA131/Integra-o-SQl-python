/*ALUNO(anome, matricula, tipo, curso) 
DISCIPLINA(dnome, dnumero, carga_horaria, departamento) 
PRE_REQUISITO(dnumero, pnumero) 
PROFESSOR(pnumero, pnome, departamento) 
TURMA(tnumero, dnumero, ano, semestre, pnumero) 
HISTORICO(matricula, tnumero, nota)*/ 

create database faculdade;
use  faculdade;

create table alunos (
Anome varchar (1000) not null unique,
Matricula int  not null primary key,
sexo varchar (20),
curso varchar (100) 
 );
 
 create table disciplina(
 dnome varchar (100),
 dnumero int primary key,
 carga_horaria varchar(100),
 departamento varchar (100)
 );

 create table PreRequisito(
 dnumero int,
 pnumero int primary key,
	constraint fk_disciplina_PreRequisito foreign key (dnumero)
	references disciplina(dnumero)
 );

create table professor (
pnumero int primary key,
pnome varchar (100),
departamento varchar (1000)
);

create table turma(
tnumero int,
dnumero int not null primary key,
ano int,
semestre varchar (20),
pnumero int,
	constraint fk_disciplina_turma foreign key (dnumero)
	references disciplina(dnumero),
	constraint fk_disciplina_professor foreign key (pnumero)
	references professor(pnumero)
 );
 drop table turma;
 
create table historico(
hist_Matricula int not null primary key unique,
tnumero int,
nota float,
	constraint fk_aluno_historico foreign key (hist_Matricula)
	references alunos(Matricula)
 );
 drop table historico;

 select * from alunos;
 select * from professor;
 select * from historico;

 
 



