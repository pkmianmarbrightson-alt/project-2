use collage;
create table students (
Student_id int primary key ,Name varchar(50),age int, dept_id int);


insert into students values (1,"Ravi",20,111);
insert into students values (2,"Priya",19,222);
insert into students values (3,"Arun",21,333);
insert into students values (5,"Gowtham",19,444);
insert into students values (6,"Nithish",23,550);

select * from students;
create table Department(
dept_id int ,deptname varchar(50),Blockname varchar(50)
);

insert into Department values (111,"CSE","A");
insert into Department values (222,"EEE","B");
insert into Department values (333,"ECE","C");
insert into Department values (444,"MTECH","D");
insert into Department values(555,"BETCH","E");

create table marks(
student_id int,marks int
);

insert into marks values (1,90);
insert into marks values (2,85);
insert into marks values (3,87);
insert into marks values (5,70);
insert into marks values (6,100);

select students.name,department.deptname
from students inner join department
on students.dept_id = department.dept_id;

select students.name,marks.marks
from students inner join marks
on students.student_id = marks.student_id;


select students.name,department.deptname,marks.marks
from students inner join department
on students.dept_id = department.dept_id
inner join marks
on students.student_id = marks.student_id;


select name, count(*) as total_students
from students
group by name;





create table employe(
emp_id int primary key,emp_name varchar(50),manager_id int,salary int,dept_id int
);
insert into employe values (1,"Ravi",0,40000,111);
insert into employe values(2,"Arun",1,20000,222);
insert into employe values(3,"Gowtham",2,20000,333);
insert into employe values(4,"Shuil",2,25000,444);
insert into employe values(5,"Devi",1,30000,555);

insert into employe values (6,"jayam",null,20000,666);
select * from employe;
update employe set manager_id = null where emp_id;



select a.emp_name as employer,
b.emp_name as manager
from employe a
left join employe b
on a.manager_id = b.emp_id
and a.emp_id < b.emp_id


#2nd ques
where b.emp_id is null;
#3rd ques


select emp_name,salary
from employe 
where salary > emp_id;

select s1.Name , s2.salary
from students s1
cross join employe s2;



select s1.dept_id ,s2.marks
from department s1 
cross join marks s2
