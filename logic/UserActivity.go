package logic

import (
	"yatori-go-console/entity/pojo"
	"yatori-go-console/utils"
	"fmt"

	"github.com/yatori-dev/yatori-go-core/api/yinghua as yinghuaApi"
	"github.com/yatori-dev/yatori-go-core/api/xuexitong as xuexitongApi"
	"github.com/yatori-dev/yatori-go-core/aggregation/yinghua"
	"github.com/yatori-dev/yatori-go-core/aggregation/xuexitong"
)

func NewExecutor() *UserActivity {
	return &UserActivity{
		stop: make(chan struct{}),
	}
}

func (e *UserActivity) Stop() {
	close(e.stop)
}

// 用户活动
type UserActivity struct {
	pojo.UserPO      //用户数据
	IsLogin     bool //是否为登录状态
	IsRunning   bool //是否在执行中，执行中的任务无法进行数据更改，需要停止运行才能
	Cache       any  //登录后的缓存数据
	stop        chan struct{}
}

// UserLoginOperation 用户登录操作
func (user *UserActivity) UserLoginOperation() error {
	switch user.AccountType {
	case "YINGHUA":
		return user. YingHuaLogin()
	case "XUEXITONG":
		return user.XueXiTongLogin()
		// 可以在这里添加更多平台的登录逻辑
	default:
		return fmt.Errorf("不支持的平台类型: %s", user.AccountType)
	}
}

// YingHuaLogin 英华平台登录
func (user *UserActivity) YingHuaLogin() error {
	cache := &yinghuaApi.YingHuaUserCache{
		PreUrl:   user.Url,
		Account:  user.Account,
		Password: user.Password,
	}
	
	// 设置代理IP
	if user.IsProxy == 1 {
		cache.IpProxySW = true
		cache.ProxyIP = "http://" + utils.RandProxyStr()
	}
	
	// 执行登录
	loginError := yinghua.YingHuaLoginAction(cache)
	if loginError != nil {
		return fmt.Errorf("英华平台登录失败: %w", loginError)
	}
	
	user.Cache = cache
	return nil
}

// XueXiTongLogin 学习通平台登录
func (user *UserActivity) XueXiTongLogin() error {
	cache := &xuexitongApi.XueXiTUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 设置代理IP
	if user.IsProxy == 1 {
		cache.IpProxySW = true
		cache.ProxyIP = "http://" + utils.RandProxyStr()
	}
	
	// 执行登录
	loginError := xuexitong.XueXiTLoginAction(cache)
	if loginError != nil {
		return fmt.Errorf("学习通平台登录失败: %w", loginError)
	}
	
	user.Cache = cache
	return nil
}

// PullCourseList 拉取课程列表
func (user *UserActivity) PullCourseList() (any, error) {
	switch user.AccountType {
	case "YINGHUA":
		return user.YingHuaPullCourseList()
	case "XUEXITONG":
		return user.XueXiTongPullCourseList()
		// 可以在这里添加更多平台的课程拉取逻辑
	default:
		return nil, fmt.Errorf("不支持的平台类型: %s", user.AccountType)
	}
}

// YingHuaPullCourseList 英华平台拉取课程列表
func (user *UserActivity) YingHuaPullCourseList() (any, error) {
	cache, ok := user.Cache.(*yinghuaApi.YingHuaUserCache)
	if !ok {
		return nil, fmt.Errorf("缓存类型错误")
	}
	
	return yinghua.CourseListAction(cache)
}

// XueXiTongPullCourseList 学习通平台拉取课程列表
func (user *UserActivity) XueXiTongPullCourseList() (any, error) {
	cache, ok := user.Cache.(*xuexitongApi.XueXiTUserCache)
	if !ok {
		return nil, fmt.Errorf("缓存类型错误")
	}
	
	return xuexitong.XueXiTPullCourseAction(cache)
}

// UserBlock 用户阻塞方法
func (user *UserActivity) UserBlock() {
	// 这里实现用户活动的主循环
}
