create database company;
use company;
create table employee(
emp_id int primary key,
Name varchar(50),dept_id varchar(50),salary int);


insert into employee values (1,"Ram","HR",30000);
insert into employee values(2,"Raj","HR",40000);
insert into employee values(3,"Ramu","IT",50000);
insert into employee values(4,"Janthi","IT",60000);
insert into employee values(5,"Priya","HR",70000);
insert into employee values(6,"Sujith","IT",70000);


select *from employee;



select name,emp_id,
count(*)over (order by emp_id) as running_count
from employee;





