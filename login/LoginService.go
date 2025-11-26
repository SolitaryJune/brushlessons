package login

import (
	"errors"
	"fmt"
	"net/http"
	"yatori-go-console/dao"
	"yatori-go-console/entity/pojo"
	"yatori-go-console/global"
	"yatori-go-console/logic"

	"github.com/gin-gonic/gin"
)

// LoginService 登录服务接口
type LoginService interface {
	Login(c *gin.Context) error
	ValidateCredentials(account, password string) error
}

// LoginServiceImpl 登录服务实现
type LoginServiceImpl struct{}

// Login 登录处理方法
func (l *LoginServiceImpl) Login(c *gin.Context) error {
	var req pojo.UserPO
	if err := c.ShouldBindJSON(&req); err != nil {
		return fmt.Errorf("请求参数错误: %w", err)
	}

	// 验证账号密码
	if err := l.ValidateCredentials(req.Account, req.Password); err != nil {
		return fmt.Errorf("账号密码验证失败: %w", err)
	}

	// 检查账号是否已存在
	user, err := dao.QueryUser(global.GlobalDB, req)
	if err != nil {
		return fmt.Errorf("查询用户失败: %w", err)
	}
	if user == nil {
		return errors.New("账号不存在")
	}

	// 使用平台登录管理器进行登录
	loginErr := QuickLogin(*user)
	if loginErr != nil {
		return fmt.Errorf("登录失败: %w", loginErr)
	}

	// 构建用户活动
	activity := logic.UserActivity{
		UserPO:  *user,
		IsLogin: true,
	}

	// 标记为已登录
	global.PutUserActivity(*user, &activity)

	return nil
}

// ValidateCredentials 验证账号密码
func (l *LoginServiceImpl) ValidateCredentials(account, password string) error {
	if account == "" {
		return errors.New("账号不能为空")
	}
	if password == "" {
		return errors.New("密码不能为空")
	}
	return nil
}

// LoginHandler 登录处理器
func LoginHandler(c *gin.Context) {
	service := &LoginServiceImpl{}
	if err := service.Login(c); err != nil {
		c.JSON(http.StatusOK, gin.H{
			"code": 400,
			"msg":  err.Error(),
		})
		return
	}

	c.JSON(http.StatusOK, gin.H{
		"code": 200,
		"msg":  "登录成功",
	})
}

// LoginWithAccountAndPassword 直接使用账号密码登录
func LoginWithAccountAndPassword(accountType, url, account, password string) error {
	// 创建用户对象
	user := &pojo.UserPO{
		AccountType: accountType,
		Url:         url,
		Account:     account,
		Password:    password,
	}

	// 使用平台登录管理器进行登录
	loginErr := QuickLogin(*user)
	if loginErr != nil {
		return fmt.Errorf("登录失败: %w", loginErr)
	}

	return nil
}