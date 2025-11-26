package login

import (
	"fmt"
	"yatori-go-console/config"
	"yatori-go-console/entity/pojo"
	"yatori-go-console/logic"
	"yatori-go-console/logic/cqie"
	"yatori-go-console/logic/enaea"
	"yatori-go-console/logic/icve"
	"yatori-go-console/logic/ketangx"
	"yatori-go-console/logic/welearn"
	"yatori-go-console/logic/xuexitong"
	"yatori-go-console/logic/yinghua"

	cqieApi "github.com/yatori-dev/yatori-go-core/api/cqie"
	enaeaApi "github.com/yatori-dev/yatori-go-core/api/enaea"
	icveApi "github.com/yatori-dev/yatori-go-core/api/icve"
	ketangxApi "github.com/yatori-dev/yatori-go-core/api/ketangx"
	welearnApi "github.com/yatori-dev/yatori-go-core/api/welearn"
	xuexitongApi "github.com/yatori-dev/yatori-go-core/api/xuexitong"
	yinghuaApi "github.com/yatori-dev/yatori-go-core/api/yinghua"
)

// PlatformLoginer 平台登录接口
type PlatformLoginer interface {
	Login(user pojo.UserPO) error
	GetPlatformName() string
}

// PlatformLoginManager 平台登录管理器
type PlatformLoginManager struct {
	loginers map[string]PlatformLoginer
}

// NewPlatformLoginManager 创建平台登录管理器
func NewPlatformLoginManager() *PlatformLoginManager {
	manager := &PlatformLoginManager{
		loginers: make(map[string]PlatformLoginer),
	}
	
	// 注册各个平台的登录器
	manager.registerLoginer("YINGHUA", &YingHuaLoginer{})
	manager.registerLoginer("XUEXITONG", &XueXiTongLoginer{})
	manager.registerLoginer("CQIE", &CqieLoginer{})
	manager.registerLoginer("ENAEA", &EnaeaLoginer{})
	manager.registerLoginer("ICVE", &IcveLoginer{})
	manager.registerLoginer("KETANGX", &KetangxLoginer{})
	manager.registerLoginer("WELEARN", &WelearnLoginer{})
	
	return manager
}

// RegisterLoginer 注册登录器
func (pm *PlatformLoginManager) registerLoginer(platform string, loginer PlatformLoginer) {
	pm.loginers[platform] = loginer
}

// LoginByPlatform 根据平台执行登录
func (pm *PlatformLoginManager) LoginByPlatform(user pojo.UserPO) error {
	loginer, exists := pm.loginers[user.AccountType]
	if !exists {
		return fmt.Errorf("不支持的平台类型: %s", user.AccountType)
	}
	
	return loginer.Login(user)
}

// YingHuaLoginer 英华平台登录器
type YingHuaLoginer struct{}

func (y *YingHuaLoginer) Login(user pojo.UserPO) error {
	// 构建配置用户对象
	configUser := config.Users{
		AccountType: user.AccountType,
		URL:         user.Url,
		Account:     user.Account,
		Password:    user.Password,
		IsProxy:     user.IsProxy,
	}
	
	// 创建缓存对象并登录
	cache := &yinghuaApi.YingHuaUserCache{
		PreUrl:   user.Url,
		Account:  user.Account,
		Password: user.Password,
	}
	
	// 执行登录
	err := yinghua.YingHuaLoginAction(cache)
	if err != nil {
		return fmt.Errorf("英华平台登录失败: %w", err)
	}
	
	return nil
}

func (y *YingHuaLoginer) GetPlatformName() string {
	return "YINGHUA"
}

// XueXiTongLoginer 学习通平台登录器
type XueXiTongLoginer struct{}

func (x *XueXiTongLoginer) Login(user pojo.UserPO) error {
	// 创建缓存对象并登录
	cache := &xuexitongApi.XueXiTUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 设置代理IP
	if user.IsProxy == 1 {
		cache.IpProxySW = true
		// 这里需要导入utils包来获取代理IP
		// cache.ProxyIP = "http://" + utils2.RandProxyStr()
	}
	
	// 执行登录
	err := xuexitong.XueXiTLoginAction(cache)
	if err != nil {
		return fmt.Errorf("学习通平台登录失败: %w", err)
	}
	
	return nil
}

func (x *XueXiTongLoginer) GetPlatformName() string {
	return "XUEXITONG"
}

// CqieLoginer 重庆工程学院平台登录器
type CqieLoginer struct{}

func (c *CqieLoginer) Login(user pojo.UserPO) error {
	// 构建配置用户对象
	configUser := config.Users{
		AccountType: user.AccountType,
		URL:         user.Url,
		Account:     user.Account,
		Password:    user.Password,
		IsProxy:     user.IsProxy,
	}
	
	// 创建缓存对象并登录
	cache := &cqieApi.CqieUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 执行登录
	err := cqie.CqieLoginAction(cache)
	if err != nil {
		return fmt.Errorf("重庆工程学院平台登录失败: %w", err)
	}
	
	return nil
}

func (c *CqieLoginer) GetPlatformName() string {
	return "CQIE"
}

// EnaeaLoginer 学习公社平台登录器
type EnaeaLoginer struct{}

func (e *EnaeaLoginer) Login(user pojo.UserPO) error {
	// 构建配置用户对象
	configUser := config.Users{
		AccountType: user.AccountType,
		URL:         user.Url,
		Account:     user.Account,
		Password:    user.Password,
		IsProxy:     user.IsProxy,
	}
	
	// 创建缓存对象并登录
	cache := &enaeaApi.EnaeaUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 执行登录
	err := enaea.EnaeaLoginAction(cache)
	if err != nil {
		return fmt.Errorf("学习公社平台登录失败: %w", err)
	}
	
	return nil
}

func (e *EnaeaLoginer) GetPlatformName() string {
	return "ENAEA"
}

// IcveLoginer 智慧职教平台登录器
type IcveLoginer struct{}

func (i *IcveLoginer) Login(user pojo.UserPO) error {
	// 构建配置用户对象
	configUser := config.Users{
		AccountType: user.AccountType,
		URL:         user.Url,
		Account:     user.Account,
		Password:    user.Password,
		IsProxy:     user.IsProxy,
	}
	
	// 创建缓存对象并登录
	cache := &icveApi.IcveUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 执行登录
	err := icve.IcveLoginAction(cache)
	if err != nil {
		return fmt.Errorf("智慧职教平台登录失败: %w", err)
	}
	
	return nil
}

func (i *IcveLoginer) GetPlatformName() string {
	return "ICVE"
}

// KetangxLoginer 码上研训平台登录器
type KetangxLoginer struct{}

func (k *KetangxLoginer) Login(user pojo.UserPO) error {
	// 构建配置用户对象
	configUser := config.Users{
		AccountType: user.AccountType,
		URL:         user.Url,
		Account:     user.Account,
		Password:    user.Password,
		IsProxy:     user.IsProxy,
	}
	
	// 创建缓存对象并登录
	cache := &ketangxApi.KetangxUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 执行登录
	err := ketangx.KetangxLoginAction(cache)
	if err != nil {
		return fmt.Errorf("码上研训平台登录失败: %w", err)
	}
	
	return nil
}

func (k *KetangxLoginer) GetPlatformName() string {
	return "KETANGX"
}

// WelearnLoginer WeLearn平台登录器
type WelearnLoginer struct{}

func (w *WelearnLoginer) Login(user pojo.UserPO) error {
	// 构建配置用户对象
	configUser := config.Users{
		AccountType: user.AccountType,
		URL:         user.Url,
		Account:     user.Account,
		Password:    user.Password,
		IsProxy:     user.IsProxy,
	}
	
	// 创建缓存对象并登录
	cache := &welearnApi.WeLearnUserCache{
		Name:     user.Account,
		Password: user.Password,
	}
	
	// 执行登录
	err := welearn.WeLearnLoginAction(cache)
	if err != nil {
		return fmt.Errorf("WeLearn平台登录失败: %w", err)
	}
	
	return nil
}

func (w *WelearnLoginer) GetPlatformName() string {
	return "WELEARN"
}

// GlobalLoginManager 全局登录管理器
var GlobalLoginManager = NewPlatformLoginManager()

// QuickLogin 快速登录方法
func QuickLogin(user pojo.UserPO) error {
	return GlobalLoginManager.LoginByPlatform(user)
}