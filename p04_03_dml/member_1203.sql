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
       SYSDATE - level as reg_dt
  from dual 
 connect by level <= 1004;

COMMIT;

--paging
SELECT TT1.RNUM NO,
       TT1.user_id,
       TT1.name,
       TT1.password,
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
             TO_CHAR(tt1.reg_dt, 'YYYY/MM/DD') reg_dt
       FROM(
          SELECT ROWNUM AS RNUM, T1.*
            FROM (
              SELECT *
                FROM MEMBER
                --WHERE LIKE 아이디(10), 이름(20)
                --WHERE user_id LIKE 'user1%'
                WHERE name LIKE '이상무2%'
               ORDER BY reg_dt DESC
              )T1
          WHERE ROWNUM <= 10
      ) TT1
      WHERE RNUM >= 1
  )A CROSS JOIN (
      SELECT COUNT(*) total_cnt
      FROM MEMBER
      --WHERE LIKE 아이디(10), 이름(20)
      --WHERE user_id LIKE 'user1%'
      WHERE name LIKE '이상무2%'
  )B
;

