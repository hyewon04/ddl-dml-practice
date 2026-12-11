SELECT * FROM MEMBER;
delete from member;
commit;

-- 단건 삭제 sql
DELETE FROM member
WHERE user_id = :user_id;

-- 회원 수정
update member
   set name = :name,
       password = :password,
       reg_dt = SYSDATE
 where user_id = :user_id;

-- insert 
INSERT INTO member
VALUES ('user01', '홍길동', '4321a', SYSDATE);

--여러명 등록: 전체 조회
SELECT COUNT(*) CNT FROM MEMBER;


SELECT user_id,
       name,
       password,
       TO_CHAR(reg_dt, 'YYYY/MM/DD HH24:MI:SS') reg_dt
  FROM member
 ORDER BY reg_dt DESC;

--paging

-- 기존 데이터 삭제
DELETE FROM MEMBER;
COMMIT;
-- 데이터 생성 : 1004
INSERT INTO MEMBER
select 'user'||level as user_id,
       '이상무'||level as name,
       '4321a'as password,
       TRUNC(DBMS_RANDOM.VALUE(0,101)) login,
       TRUNC(DBMS_RANDOM.VALUE(0,61) )recommend,
       DECODE(MOD(LEVEL,3),0,10,
                           1,20,
                           2,30)as grade,
       'jame'|| LEVEL || '@naver.com' as email,
       SYSDATE +1 - (level/60*60) as reg_dt
  from dual 
 connect by level <= 1004;

COMMIT;

--paging
SELECT TT1.RNUM NO,
       TT1.user_id,
       TT1.name,
       TT1.password,
       TT1.login,
       TT1.recommend,
       TT1.grade,
       TT1.email,
       TO_CHAR(tt1.reg_dt, 'YYYY/MM/DD') reg_dt
  FROM(
SELECT ROWNUM AS RNUM, T1.*
  FROM (
    SELECT *
    FROM MEMBER
    -- where
    ORDER BY reg_dt DESC
    )T1
 WHERE ROWNUM <= 10
) TT1
WHERE RNUM >= 1
;

-- 총 글수
SELECT COUNT(*) total_cnt
  FROM MEMBER;
  -- WHERE

SELECT A.*,
       B.*
  FROM(
      SELECT TT1.RNUM NO,
             TT1.user_id,
             TT1.name,
             TT1.password,
             TT1.login,
             TT1.recommend,
             TT1.grade,
             TT1.email,
             -- 당일이면 시:분, 그렇지 않으면 년/월/일
             DECODE(TO_CHAR(SYSDATE,'YYYYMMDD'), TO_CHAR(tt1.reg_dt,'YYYYMMDD'),
                                                 TO_CHAR(tt1.reg_dt,'HH24:MI'),
                                                 TO_CHAR(tt1.reg_dt,'YYYY/MM/DD')) as reg_dt 
       FROM(
          SELECT ROWNUM AS RNUM, T1.*
            FROM (
              SELECT *
                FROM MEMBER
                --{where sql}
               ORDER BY reg_dt DESC
              )T1
          WHERE ROWNUM <= :page_size * (:page_no -1) + :page_size
      ) TT1
      WHERE RNUM >= :page_size * (:page_no -1) + 1
  )A CROSS JOIN (
      SELECT COUNT(*) total_cnt
      FROM MEMBER
      --{where sql}
  )B
;

------------------------------------------- insert
SELECT * FROM MEMBER;

insert into member (
   user_id,
   name,
   password,
   login,
   recommend,
   grade,
   email,
   reg_dt
) values
   ( :user_id,
     :name,
     :password,
     :login,
     :recommend,
     :grade,
     :email,
     SYSDATE );

rollback;
commit;

--------------------------------------------- select
select user_id,
       name,
       password,
       login,
       recommend,
       grade,
       email,
       TO_CHAR(reg_dt,'YYYY-MM-DD HH24:MI:SS') reg_dt
  from member
 where user_id = :user_id;

-------------------------------------------- update
update member
   set
    name = :name
   ,password = :password
   ,login = :login
   ,recommend = :recommend
   ,grade = :grade
   ,email = :email
   ,reg_dt = :SYSDATE
 where user_id = :user_id;


 update member
   set
    grade = :grade
 where user_id = :user_id;

